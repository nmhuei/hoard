#!/usr/bin/env python3
from pathlib import Path
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path(__file__).resolve().parent
DLL = ROOT / "extracted" / "GameAssembly.dll"
OUT = ROOT / "logs" / "tryopen_tail.txt"
BASE = 0x180000000
START = 0x1807FCE80
SIZE = 0x980

data = DLL.read_bytes()
off = START - BASE
code = data[off:off + SIZE]
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False
md.skipdata = True

with OUT.open("w") as f:
    f.write(f"TryOpen tail VA {START:#x} off {off:#x} size {SIZE:#x}\n")
    for insn in md.disasm(code, START):
        f.write(f"{insn.address:#x}: {insn.mnemonic:7} {insn.op_str}\n")

print(OUT)
