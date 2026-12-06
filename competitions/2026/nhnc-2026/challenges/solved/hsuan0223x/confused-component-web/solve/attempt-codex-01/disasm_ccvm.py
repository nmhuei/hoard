#!/usr/bin/env python3
from pathlib import Path

blob = Path("solve/attempt-codex-01/wasm_analysis/ccvm_blob.bin").read_bytes()
prog = blob[73:]  # magic(6), flags(1), little length(2), 64-byte digest
digest = blob[9:73]
print("digest", digest.hex())
print("prog_len", len(prog), "first", prog[:16].hex())

formats = {
    0x00: 0,
    0x01: 1,
    0x02: 2,
    0x03: 2,
    0x04: 3,
    0x05: 2,
    0x06: 2,
    0x07: 0,
    0x08: 2,
    0x09: 0,
    0x0A: 3,
    0x0B: 0,
    0x0C: 0,
    0x0D: 0,
    0x0E: 0,
    0x0F: 0,
    0x10: 0,
    0x11: 0,
    0x12: 0,
    0x13: 0,
    0x14: 0,
    0x15: 0,
    0x16: 0,
    0x17: 0,
    0x18: 0,
    0x19: 0,
    0x1A: 0,
    0x1B: 0,
    0x1C: 0,
    0x1D: 0,
    0x1E: 0,
    0x1F: 0,
    0x20: 0,
    0x21: 0,
    0x22: 0,
    0x23: 0,
    0x24: 0,
    0x25: 0,
    0x26: 0,
    0x27: 0,
    0x28: 0,
    0x29: 0,
    0x2A: 0,
    0x2B: 0,
    0x2C: 0,
    0x2D: 0,
    0x2E: 0,
}

def parse(fmt):
    pc = 0
    out = []
    while pc < len(prog):
        op = prog[pc]; pc += 1
        if op == 0xff:
            out.append((pc-1, op, []))
            return out, pc
        if op not in fmt:
            raise ValueError((pc-1, op))
        n = fmt[op]
        args = list(prog[pc:pc+n]); pc += n
        out.append((pc-n-1, op, args))
    return out, pc

try:
    ins, pc = parse(formats)
    for off, op, args in ins:
        print(f"{off:04x}: {op:02x} {' '.join(f'{a:02x}' for a in args)}")
    print("pc", pc)
except Exception as e:
    print("parse failed", e)

print("\nRecord view:")
pc = 0
while pc < len(prog):
    print(f"{pc:04x}: {prog[pc:pc+28].hex(' ')}")
    pc += 28
