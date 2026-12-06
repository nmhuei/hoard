#!/usr/bin/env python3
from pathlib import Path
import struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path("solve/attempt-codex-01")
DLL = ROOT / "extracted/GameAssembly.dll"
OUT = ROOT / "logs/helper_calls_disasm.txt"

SECTIONS = [
    (".text", 0x180001000, 0x3f3000, 0x400),
    ("il2cpp", 0x1803f4000, 0x18ff000, 0x3f3200),
    (".rdata", 0x181cf3000, 0x8a0000, 0x1cf1400),
    (".data", 0x182593000, 0x4a5000, 0x2590e00),
]
FUNCS = [
    ("fmt_or_hash_1800023d0", 0x1800023d0, 0x280),
    ("fmt_or_hash_18000c320", 0x18000c320, 0x360),
    ("fmt_or_hash_180002340", 0x180002340, 0x260),
    ("copy_bytes_1803ef910", 0x1803ef910, 0x180),
    ("zero_bytes_1803ef550", 0x1803ef550, 0x120),
    ("type_or_string_18033f900", 0x18033f900, 0x120),
    ("static_addr_18033f550", 0x18033f550, 0x120),
    ("array_copy_or_equal_18033ed30", 0x18033ed30, 0x160),
    ("string_equal_18033ec50", 0x18033ec50, 0x160),
    ("string_hash_18033ec10", 0x18033ec10, 0x160),
]

def va_to_off(va):
    for _, base, size, raw in SECTIONS:
        if base <= va < base + size:
            return raw + (va - base)
    raise ValueError(hex(va))

data = DLL.read_bytes()
md = Cs(CS_ARCH_X86, CS_MODE_64)
lines = []
for name, va, size in FUNCS:
    off = va_to_off(va)
    lines.append(f"\n== {name} va=0x{va:x} off=0x{off:x} ==")
    for ins in md.disasm(data[off:off+size], va):
        lines.append(f"0x{ins.address:x}: {ins.mnemonic:7s} {ins.op_str}")
        if ins.mnemonic == "ret" and ins.address > va + 8:
            # keep going: several adjacent tiny functions share helper neighborhood
            pass
OUT.write_text("\n".join(lines) + "\n")
print(OUT)
