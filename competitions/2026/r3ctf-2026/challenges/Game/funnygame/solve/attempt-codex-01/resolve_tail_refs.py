#!/usr/bin/env python3
from pathlib import Path
import re, struct

ROOT = Path(__file__).resolve().parent
DLL = ROOT / "extracted" / "GameAssembly.dll"
DIS = ROOT / "logs" / "tryopen_tail.txt"
OUT = ROOT / "logs" / "tail_refs.txt"
BASE = 0x180000000
data = DLL.read_bytes()

def read_u64_va(va):
    off = va - BASE
    if off < 0 or off + 8 > len(data):
        return None
    return struct.unpack_from("<Q", data, off)[0]

def hexdump_va(va, n=64):
    off = va - BASE
    if off < 0 or off >= len(data):
        return ""
    b = data[off:off+n]
    asc = "".join(chr(x) if 32 <= x < 127 else "." for x in b)
    return b.hex() + " ascii=" + asc

def try_utf16_at_va(va):
    off = va - BASE
    if off < 0 or off + 0x18 > len(data):
        return None
    # Common Il2CppString: klass*, monitor*, int32 length, utf16 chars.
    ln = struct.unpack_from("<I", data, off + 0x10)[0]
    if 0 < ln < 300 and off + 0x14 + 2*ln <= len(data):
        raw = data[off+0x14:off+0x14+2*ln]
        try:
            s = raw.decode("utf-16le")
        except UnicodeDecodeError:
            return None
        if all((c == "\n" or c == "\r" or c == "\t" or 32 <= ord(c) < 127) for c in s):
            return s
    return None

lines = []
for line in DIS.read_text(errors="replace").splitlines():
    m = re.match(r"(0x[0-9a-f]+): .*qword ptr \[rip \+ (0x[0-9a-f]+)\]", line)
    if not m:
        continue
    insn_va = int(m.group(1), 16)
    disp = int(m.group(2), 16)
    # Conservative length estimate: parse the already-disassembled target by matching common RIP form.
    # For x64 mov/call rip-relative in this log, instruction length is usually 7.
    target = insn_va + 7 + disp
    val = read_u64_va(target)
    lines.append(f"{line}")
    lines.append(f"  rip_target={target:#x} file={target-BASE:#x} qword={val:#x}" if val is not None else f"  rip_target={target:#x} unreadable")
    if val:
        s = try_utf16_at_va(val)
        if s:
            lines.append(f"  utf16_string_at_qword={s!r}")
        lines.append(f"  target_bytes={hexdump_va(target, 48)}")
        if BASE <= val < BASE + len(data):
            lines.append(f"  qword_bytes={hexdump_va(val, 96)}")

OUT.write_text("\n".join(lines) + "\n")
print(OUT)
