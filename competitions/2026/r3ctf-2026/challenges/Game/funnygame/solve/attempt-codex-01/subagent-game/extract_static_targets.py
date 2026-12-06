#!/usr/bin/env python3
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
DIS = ROOT / "logs/custom_disasm.txt"
DLL = ROOT / "extracted/GameAssembly.dll"
OUT = Path(__file__).with_name("static_targets.md")

def u32(data, off):
    return struct.unpack_from("<I", data, off)[0]

def i32(data, off):
    return struct.unpack_from("<i", data, off)[0]

def hexdump(data, start, n=64):
    chunk = data[start:start+n]
    asc = "".join(chr(c) if 32 <= c < 127 else "." for c in chunk)
    return f"hex={chunk.hex()} ascii={asc}"

def main():
    text = DIS.read_text()
    data = DLL.read_bytes()
    lines = ["# Static Targets", ""]

    current = None
    hits = []
    for line in text.splitlines():
        m = re.match(r"== (.+?) idx=.* va=0x([0-9a-f]+) off=0x([0-9a-f]+)", line)
        if m:
            current = (m.group(1), int(m.group(2), 16), int(m.group(3), 16))
            continue
        m = re.search(r"0x([0-9a-f]+): .* qword ptr \[rax \+ 0x80\]", line)
        if m and current:
            last_base = int(m.group(1), 16)
            continue
        m = re.search(r"0x([0-9a-f]+): (add|sub)\s+rdx, ([-+]?0x[0-9a-f]+)", line)
        if m and current:
            va = int(m.group(1), 16)
            op = m.group(2)
            imm = int(m.group(3).replace("+", ""), 16)
            if op == "sub":
                imm = -imm
            if -0x400 <= imm <= 0x400:
                hits.append((current[0], va, imm))
        m = re.search(r"0x([0-9a-f]+): lea\s+rcx, \[rip \+ 0x([0-9a-f]+)\]", line)
        if m and current:
            va = int(m.group(1), 16)
            target = va + 7 + int(m.group(2), 16)
            hits.append((current[0], va, f"rip_target=0x{target:x}"))

    lines.append("## Accessor-Like Offsets")
    for name, va, imm in hits:
        if isinstance(imm, int):
            lines.append(f"- `{name}` at `0x{va:x}` references static offset `{imm:+#x}`")
        else:
            lines.append(f"- `{name}` at `0x{va:x}` references `{imm}`")

    lines.append("")
    lines.append("## Nearby PE Data For RIP Targets")
    image_base = 0x180000000
    for name, va, imm in hits:
        if not isinstance(imm, str) or not imm.startswith("rip_target="):
            continue
        target = int(imm.split("=")[1], 16)
        off = target - image_base
        if 0 <= off < len(data):
            lines.append(f"- `{name}` `0x{va:x}` -> VA `0x{target:x}` file `0x{off:x}`: {hexdump(data, off, 96)}")

    OUT.write_text("\n".join(lines) + "\n")
    print(OUT)

if __name__ == "__main__":
    main()
