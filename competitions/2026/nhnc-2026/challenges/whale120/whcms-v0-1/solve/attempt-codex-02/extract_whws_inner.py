#!/usr/bin/env python3
import argparse
import json
import struct
from pathlib import Path


FNV_OFF = 0xCBF29CE484222325
FNV_PRIME = 0x100000001B3
COMP_LEN = 0x5F32
INNER_LEN = 0x13F00
COMP_FNV = 0xBDFDFBD0EF7D5A27
INNER_FNV = 0xD6BB0454C97C80E4


def fnv1a64(data):
    h = FNV_OFF
    for b in data:
        h ^= b
        h = (h * FNV_PRIME) & 0xFFFFFFFFFFFFFFFF
    return h


def fnv1a64_loader_final_xor(data):
    h = FNV_OFF
    last_xor = h
    for b in data:
        last_xor = h ^ b
        h = (last_xor * FNV_PRIME) & 0xFFFFFFFFFFFFFFFF
    return last_xor & 0xFFFFFFFFFFFFFFFF


def mix32(x):
    x &= 0xFFFFFFFF
    y = x ^ (x >> 16)
    y = (y * 0x7FEB352D) & 0xFFFFFFFF
    y ^= y >> 15
    y = (y * 0x846CA68B) & 0xFFFFFFFF
    z = y ^ (y >> 16)
    if (y >> 16) == y:
        return 0x4D595DF4
    return z & 0xFFFFFFFF


def parse_sections(data):
    if data[:4] != b"\x7fELF" or data[4] != 2 or data[5] != 1:
        raise ValueError("expected little-endian ELF64")
    eh = struct.unpack_from("<16sHHIQQQIHHHHHH", data, 0)
    shoff, shentsz, shnum, shstrndx = eh[6], eh[11], eh[12], eh[13]
    secs = []
    for i in range(shnum):
        vals = struct.unpack_from("<IIQQQQIIQQ", data, shoff + i * shentsz)
        secs.append({
            "idx": i, "name_off": vals[0], "type": vals[1], "flags": vals[2],
            "addr": vals[3], "offset": vals[4], "size": vals[5],
            "link": vals[6], "info": vals[7], "align": vals[8], "entsize": vals[9],
        })
    shstr = secs[shstrndx]
    names = data[shstr["offset"]:shstr["offset"] + shstr["size"]]
    for s in secs:
        end = names.find(b"\0", s["name_off"])
        s["name"] = names[s["name_off"]:end].decode("utf-8", "replace") if end >= 0 else ""
    return secs


def va_to_off(secs, va):
    for s in secs:
        if s["addr"] and s["addr"] <= va < s["addr"] + s["size"]:
            return s["offset"] + (va - s["addr"])
    raise ValueError(f"no section for VA 0x{va:x}")


def decrypt_chunks(data, secs):
    table_off = va_to_off(secs, 0x9B00)
    comp = bytearray(COMP_LEN)
    entries = []
    for i in range(16):
        off = table_off + i * 0x20
        src_va, size, dst_off, key, expected = struct.unpack_from("<QIII4xQ", data, off)
        src_off = va_to_off(secs, src_va)
        src = data[src_off:src_off + size]
        if dst_off + size > len(comp):
            raise ValueError(f"entry {i}: dst overflow")
        seed = ((dst_off ^ key) ^ ((size << 7) & 0xFFFFFFFF)) & 0xFFFFFFFF
        dec = bytearray()
        for j, b in enumerate(src):
            seed = mix32((seed + j + 0x6D2B79F5) & 0xFFFFFFFF)
            t10 = (seed ^ (seed >> 11)) & 0xFFFFFFFF
            t11 = (seed >> 23) & 0xFFFFFFFF
            dec.append(((b - t11) & 0xFF) ^ (t10 & 0xFF))
        got = fnv1a64(dec)
        entries.append({
            "idx": i, "src_va": hex(src_va), "src_off": hex(src_off), "size": size,
            "dst_off": dst_off, "key": hex(key), "expected_fnv": hex(expected),
            "got_fnv": hex(got), "ok": got == expected,
        })
        if got != expected:
            raise ValueError(f"entry {i}: FNV mismatch got {got:016x} expected {expected:016x}")
        comp[dst_off:dst_off + size] = dec
    got_comp = fnv1a64_loader_final_xor(comp)
    if got_comp != COMP_FNV:
        raise ValueError(f"compressed FNV mismatch got {got_comp:016x} expected {COMP_FNV:016x}")
    return bytes(comp), entries


def decompress(comp):
    out = bytearray()
    pos = 0
    while True:
        if pos >= len(comp):
            raise ValueError("ran out of input before output complete")
        flags = comp[pos]
        pos += 1
        for bit in range(8):
            if flags & (1 << bit):
                if pos == len(comp):
                    raise ValueError("literal at EOF")
                out.append(comp[pos])
                pos += 1
            else:
                if pos + 1 >= len(comp):
                    raise ValueError("backref at EOF")
                b0, b1 = comp[pos], comp[pos + 1]
                pos += 2
                dist = (b0 << 4) | (b1 >> 4)
                length = (b1 & 0xF) + 3
                if dist == 0 or dist > len(out):
                    raise ValueError(f"bad backref dist={dist} out={len(out)} pos={pos}")
                for _ in range(length):
                    if len(out) == INNER_LEN:
                        break
                    out.append(out[-dist])
            if len(out) == INNER_LEN:
                if pos != len(comp):
                    raise ValueError(f"output complete early but input remains pos=0x{pos:x}/0x{len(comp):x}")
                got = fnv1a64_loader_final_xor(out)
                if got != INNER_FNV:
                    raise ValueError(f"inner FNV mismatch got {got:016x} expected {INNER_FNV:016x}")
                return bytes(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", default="solve/attempt-codex-02/work/handout-extract/dist/bin/whws")
    ap.add_argument("--outdir", default="solve/attempt-codex-02/work/whws-inner")
    args = ap.parse_args()
    data = Path(args.bin).read_bytes()
    secs = parse_sections(data)
    comp, entries = decrypt_chunks(data, secs)
    inner = decompress(comp)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "whws_compressed.bin").write_bytes(comp)
    (outdir / "whws_inner.elf").write_bytes(inner)
    summary = {
        "input": args.bin,
        "compressed_len": len(comp),
        "inner_len": len(inner),
        "compressed_fnv": hex(fnv1a64_loader_final_xor(comp)),
        "inner_fnv": hex(fnv1a64_loader_final_xor(inner)),
        "inner_magic": inner[:16].hex(),
        "entries": entries,
    }
    (outdir / "extract_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
