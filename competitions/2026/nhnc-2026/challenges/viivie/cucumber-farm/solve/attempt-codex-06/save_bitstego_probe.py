#!/usr/bin/env python3
import base64
import binascii
import io
import itertools
import json
import pickletools
import re
import struct
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "save-bitstego-probe" / time.strftime("%Y%m%d-%H%M%S")
README = ROOT / "README.md"
FLAG_RE = re.compile(rb"NHNC\{[^}\r\n]{0,200}\}")
SAMPLE_RE = re.compile(
    r"SAMPLE\s+(\d+):\s+digest=([0-9a-f]{64})\s+b64\(pickle\)=([A-Za-z0-9+/=]+)",
    re.S,
)


def bits_to_bytes(bits, lsb_first=False):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        chunk = bits[i:i + 8]
        if lsb_first:
            val = sum((bit & 1) << j for j, bit in enumerate(chunk))
        else:
            val = 0
            for bit in chunk:
                val = (val << 1) | (bit & 1)
        out.append(val)
    return bytes(out)


def ascii_ratio(bs):
    if not bs:
        return 0.0
    return sum(32 <= b < 127 or b in (9, 10, 13) for b in bs) / len(bs)


def scan_channel(name, data, hits, previews):
    flags = [m.decode("utf-8", "replace") for m in FLAG_RE.findall(data)]
    for f in flags:
        hits.append({"channel": name, "flag": f})
    if ascii_ratio(data) > 0.65 and len(data) >= 8:
        previews.append({"channel": name, "preview": data[:300].decode("utf-8", "replace"), "length": len(data)})


def disassemble(raw):
    ops = []
    floats = []
    strings = []
    ints = []
    try:
        for opcode, arg, pos in pickletools.genops(raw):
            ops.append({"pos": pos, "opcode": opcode.name, "arg": repr(arg)[:200]})
            if opcode.name == "BINFLOAT":
                # BINFLOAT payload follows opcode byte, big-endian IEEE754.
                payload = raw[pos + 1:pos + 9]
                if len(payload) == 8:
                    value = struct.unpack(">d", payload)[0]
                    floats.append({"pos": pos, "payload_hex": payload.hex(), "value": value})
            if isinstance(arg, str):
                strings.append({"pos": pos, "opcode": opcode.name, "value": arg})
            if isinstance(arg, int):
                ints.append({"pos": pos, "opcode": opcode.name, "value": arg})
    except Exception as exc:
        ops.append({"error": repr(exc)})
    return ops, floats, strings, ints


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    text = README.read_text(encoding="utf-8", errors="replace")
    samples = []
    for idx, digest, b64 in SAMPLE_RE.findall(text):
        raw = base64.b64decode(b64)
        ops, floats, strings, ints = disassemble(raw)
        samples.append({
            "idx": int(idx),
            "digest": digest,
            "b64": b64,
            "raw": raw,
            "ops": ops,
            "floats": floats,
            "strings": strings,
            "ints": ints,
        })

    hits = []
    previews = []
    channels = {}
    channels["all_raw"] = b"".join(s["raw"] for s in samples)
    channels["all_digest_bytes"] = b"".join(bytes.fromhex(s["digest"]) for s in samples)
    channels["all_b64_text"] = "".join(s["b64"] for s in samples).encode()
    channels["all_digest_hex"] = "".join(s["digest"] for s in samples).encode()

    # Deltas and XORs between adjacent samples can expose deliberately placed bit carriers.
    for a, b in zip(samples, samples[1:]):
        m = min(len(a["raw"]), len(b["raw"]))
        channels[f"raw_xor_{a['idx']}_{b['idx']}"] = bytes(x ^ y for x, y in zip(a["raw"][:m], b["raw"][:m]))
        channels[f"raw_delta_{a['idx']}_{b['idx']}"] = bytes((y - x) & 0xff for x, y in zip(a["raw"][:m], b["raw"][:m]))
        da, db = bytes.fromhex(a["digest"]), bytes.fromhex(b["digest"])
        channels[f"digest_xor_{a['idx']}_{b['idx']}"] = bytes(x ^ y for x, y in zip(da, db))

    # Low bits of pickle bytes, digest bytes, base64 sextets, and digest nibbles.
    for source_name, source in list(channels.items()):
        for bit in range(8):
            bits = [(byte >> bit) & 1 for byte in source]
            channels[f"{source_name}_bit{bit}_msbpack"] = bits_to_bytes(bits, lsb_first=False)
            channels[f"{source_name}_bit{bit}_lsbpack"] = bits_to_bytes(bits, lsb_first=True)

    b64_alphabet = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    b64_map = {c: i for i, c in enumerate(b64_alphabet)}
    sextets = [b64_map[c] for s in samples for c in s["b64"].encode() if c in b64_map]
    for bit in range(6):
        bits = [(x >> bit) & 1 for x in sextets]
        channels[f"b64_sextet_bit{bit}_msbpack"] = bits_to_bytes(bits, False)
        channels[f"b64_sextet_bit{bit}_lsbpack"] = bits_to_bytes(bits, True)

    digest_nibbles = []
    for s in samples:
        digest_nibbles.extend(int(c, 16) for c in s["digest"])
    for bit in range(4):
        bits = [(x >> bit) & 1 for x in digest_nibbles]
        channels[f"digest_nibble_bit{bit}_msbpack"] = bits_to_bytes(bits, False)
        channels[f"digest_nibble_bit{bit}_lsbpack"] = bits_to_bytes(bits, True)

    # IEEE754 timestamp payload views.
    float_payloads = bytes.fromhex("".join(f["payload_hex"] for s in samples for f in s["floats"]))
    channels["float_payloads_big_endian"] = float_payloads
    channels["float_payloads_reversed_each"] = b"".join(bytes.fromhex(f["payload_hex"])[::-1] for s in samples for f in s["floats"])
    for bit in range(8):
        bits = [(byte >> bit) & 1 for byte in float_payloads]
        channels[f"float_payloads_bit{bit}_msbpack"] = bits_to_bytes(bits, False)
        channels[f"float_payloads_bit{bit}_lsbpack"] = bits_to_bytes(bits, True)

    for name, data in channels.items():
        scan_channel(name, data, hits, previews)
        rev = data[::-1]
        scan_channel(name + "_reversed", rev, hits, previews)

    compact_samples = []
    for s in samples:
        compact_samples.append({
            "idx": s["idx"],
            "raw_len": len(s["raw"]),
            "digest": s["digest"],
            "strings": s["strings"],
            "ints": s["ints"],
            "floats": s["floats"],
            "opcodes": [op["opcode"] for op in s["ops"][:80]],
        })

    summary = {
        "sample_count": len(samples),
        "samples": compact_samples,
        "flags": hits,
        "ascii_previews": previews[:200],
        "channel_count": len(channels),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "sample_count": len(samples),
        "flag_count": len(hits),
        "preview_count": len(previews),
        "channel_count": len(channels),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
