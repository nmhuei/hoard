#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import struct
import sys
from dataclasses import dataclass
from pathlib import Path

import pefile
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_READ, UC_HOOK_MEM_WRITE, UcError
from unicorn.x86_const import *  # noqa: F403

# All supporting modules live in the same directory in the curated submission package
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solve_operand_angr import solve as solve_raw_operand  # noqa: E402
from emu_sample import RET_SENTINEL, STACK, STACK_SIZE, map_pe, patch_imports, ret  # noqa: E402


OLD_TO_HINT = [
    (0x8DB4CBBF, "a"),
    (0x3BB7E401, "b"),
    (0x8A508236, "c"),
    (0x3BBEDBFF, "d"),
]
OLD_VALUES = {old for old, _name in OLD_TO_HINT}
U32 = 0xFFFFFFFF


@dataclass
class ReadEvent:
    idx: int
    count: int
    rip: int
    addr: int
    off: int
    size: int


@dataclass
class RotorEvent:
    old: int
    write_count: int
    write_rip: int
    read_idx: int
    read_rip: int
    read_off: int
    read_occurrence: int


def parse_hint(s: str) -> dict[str, int]:
    out = {k: int(v, 16) for k, v in re.findall(r"\b([abcd])=0x([0-9a-fA-F]+)", s)}
    missing = [k for k in "abcd" if k not in out]
    if missing:
        raise ValueError(f"missing hint keys: {missing}")
    return out


def pe_ranges(sample: Path):
    pe = pefile.PE(str(sample), fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    ranges = []
    for sec in pe.sections:
        lo = base + sec.VirtualAddress
        hi = lo + sec.SizeOfRawData
        ranges.append((lo, hi, sec.PointerToRawData))
    return ranges


def off_of(ranges, addr: int) -> int | None:
    for lo, hi, raw in ranges:
        if lo <= addr < hi:
            return raw + (addr - lo)
    return None


def section_range_for_off(sample: Path, off: int) -> tuple[int, int, str]:
    pe = pefile.PE(str(sample), fast_load=True)
    for sec in pe.sections:
        lo = sec.PointerToRawData
        hi = lo + sec.SizeOfRawData
        if lo <= off < hi:
            name = sec.Name.rstrip(b"\0").decode("latin1", "replace")
            return lo, hi, name
    raise ValueError(f"file offset 0x{off:x} outside PE sections")


def trace_first_put(sample: Path) -> tuple[list[ReadEvent], list[RotorEvent], bytes]:
    data = sample.read_bytes()
    ranges = pe_ranges(sample)
    pe, uc = map_pe(sample)
    imports = patch_imports(pe, uc)
    base = pe.OPTIONAL_HEADER.ImageBase
    stack_top = STACK + STACK_SIZE // 2
    reads: list[ReadEvent] = []
    rotors: list[RotorEvent] = []
    seen_old: set[int] = set()
    rip_occ: dict[int, int] = {}
    out = bytearray()
    count = 0

    def hook_read(uc, _access, addr, size, _value, _user):
        off = off_of(ranges, addr)
        if off is None:
            return
        rip = uc.reg_read(UC_X86_REG_RIP)
        ev = ReadEvent(len(reads), count, rip, addr, off, size)
        reads.append(ev)
        rip_occ[rip] = rip_occ.get(rip, 0) + 1

    def hook_write(uc, _access, addr, size, value, _user):
        val = int(value) & U32
        if size != 4 or val not in OLD_VALUES or val in seen_old:
            return
        if not (stack_top - 0x100 <= addr <= stack_top + 0x10):
            return
        candidates = [ev for ev in reads if ev.size == 4 and ev.count < count]
        if not candidates:
            return
        read_ev = candidates[-1]
        occurrence = sum(1 for ev in reads[: read_ev.idx + 1] if ev.rip == read_ev.rip)
        rotors.append(
            RotorEvent(
                old=val,
                write_count=count,
                write_rip=uc.reg_read(UC_X86_REG_RIP),
                read_idx=read_ev.idx,
                read_rip=read_ev.rip,
                read_off=read_ev.off,
                read_occurrence=occurrence,
            )
        )
        seen_old.add(val)
        if len(seen_old) == len(OLD_VALUES):
            # Keep running to first putchar so the suffix re-encoder has all
            # first-output pcode reads, but we do not need later outputs.
            pass

    def hook_code(uc, addr, _size, _user):
        nonlocal count
        count += 1
        if addr == RET_SENTINEL:
            uc.emu_stop()
            return
        if addr in imports:
            name = imports[addr]
            if name.endswith("!putchar"):
                ch = uc.reg_read(UC_X86_REG_RCX) & 0xFF
                out.append(ch)
                ret(uc, ch)
                uc.emu_stop()
            else:
                ret(uc, 0)

    uc.hook_add(UC_HOOK_MEM_READ, hook_read)
    uc.hook_add(UC_HOOK_MEM_WRITE, hook_write)
    uc.hook_add(UC_HOOK_CODE, hook_code)
    try:
        uc.emu_start(base + 0x1000, RET_SENTINEL, count=1_000_000)
    except UcError as exc:
        raise RuntimeError(f"trace failed: {exc} rip=0x{uc.reg_read(UC_X86_REG_RIP):x}") from exc
    missing = OLD_VALUES - seen_old
    if missing:
        raise RuntimeError(f"missing rotor writes: {[hex(x) for x in sorted(missing)]}")
    rotors.sort(key=lambda ev: ev.write_count)
    return reads, rotors, bytes(out)


def overlaps(a: int, alen: int, b: int, blen: int) -> bool:
    return max(a, b) < min(a + alen, b + blen)


def xor_patch(data: bytearray, off: int, size: int, delta: int) -> None:
    if size == 1:
        data[off] ^= delta & 0xFF
    elif size == 2:
        old = struct.unpack_from("<H", data, off)[0]
        struct.pack_into("<H", data, off, old ^ (delta & 0xFFFF))
    elif size == 4:
        old = struct.unpack_from("<I", data, off)[0]
        struct.pack_into("<I", data, off, old ^ (delta & U32))
    elif size == 8:
        old = struct.unpack_from("<Q", data, off)[0]
        struct.pack_into("<Q", data, off, old ^ (delta & U32))


def run_output(sample: Path, max_count: int = 1_000_000) -> bytes:
    pe, uc = map_pe(sample)
    imports = patch_imports(pe, uc)
    base = pe.OPTIONAL_HEADER.ImageBase
    out = bytearray()
    count = 0

    def hook(uc, addr, _size, _user):
        nonlocal count
        count += 1
        if addr == RET_SENTINEL:
            uc.emu_stop()
            return
        if addr in imports:
            name = imports[addr]
            if name.endswith("!putchar"):
                ch = uc.reg_read(UC_X86_REG_RCX) & 0xFF
                out.append(ch)
                ret(uc, ch)
            else:
                ret(uc, 0)

    uc.hook_add(UC_HOOK_CODE, hook)
    try:
        uc.emu_start(base + 0x1000, RET_SENTINEL, count=max_count)
    except UcError as exc:
        raise RuntimeError(f"emu failed after {len(out)} bytes {bytes(out)!r}: {exc}") from exc
    return bytes(out)


def patch_sample(sample: Path, out_path: Path, hint: str, target: bytes | None = None) -> tuple[bytes, list[str]]:
    hints = parse_hint(hint)
    reads, rotors, base_out = trace_first_put(sample)
    desired_by_old = {old: hints[name] for old, name in OLD_TO_HINT}
    rotor_by_read = {ev.read_idx: ev for ev in rotors}
    start_idx = min(rotor_by_read)
    pcode_lo, pcode_hi, pcode_name = section_range_for_off(sample, reads[start_idx].off)
    current = bytearray(sample.read_bytes())
    temp = out_path.with_suffix(".work.exe")
    touched: list[tuple[int, int]] = []
    notes = [f"base_first={base_out!r}", f"pcode_section={pcode_name} raw=0x{pcode_lo:x}..0x{pcode_hi:x}"]
    delta = 0

    for rd in reads[start_idx:]:
        ev = rotor_by_read.get(rd.idx)
        if ev is not None:
            want = desired_by_old[ev.old] & U32
            temp.write_bytes(current)
            raw = solve_raw_operand(temp, ev.read_rip, ev.read_off, ev.read_occurrence, ev.write_rip, want)
            struct.pack_into("<I", current, ev.read_off, raw)
            touched.append((ev.read_off, 4))
            delta ^= ev.old ^ want
            delta &= U32
            notes.append(
                f"old=0x{ev.old:08x}->0x{want:08x} read_off=0x{ev.read_off:x} "
                f"read_rip=0x{ev.read_rip:x} occ={ev.read_occurrence} write=0x{ev.write_rip:x} "
                f"raw=0x{raw:08x} delta=0x{delta:08x}"
            )
            continue
        if not delta:
            continue
        if not (pcode_lo <= rd.off and rd.off + rd.size <= pcode_hi):
            continue
        if any(overlaps(rd.off, rd.size, old_off, old_size) for old_off, old_size in touched):
            continue
        xor_patch(current, rd.off, rd.size, delta)
        touched.append((rd.off, rd.size))

    out_path.write_bytes(current)
    try:
        temp.unlink()
    except FileNotFoundError:
        pass
    if target is not None:
        got = run_output(out_path)
        notes.append(f"verify_output={got!r}")
        if got != target:
            raise RuntimeError(f"patched output mismatch: got {got!r}, want {target!r}")
    return bytes(current), notes


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("sample", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--hint", required=True)
    ap.add_argument("--target")
    args = ap.parse_args()
    target = args.target.encode("utf-8").decode("unicode_escape").encode("latin1") if args.target else None
    _blob, notes = patch_sample(args.sample, args.out, args.hint, target)
    for line in notes:
        print(line)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
