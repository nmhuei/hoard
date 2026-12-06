#!/usr/bin/env python3
from pathlib import Path

wasm = Path("solve/attempt-codex-01/direct_semicolon/12.body").read_bytes()
marker = b"CCVM1@"
pos = wasm.index(marker)
blob = wasm[pos:]
Path("solve/attempt-codex-01/wasm_analysis/ccvm_blob.bin").write_bytes(blob)
print("ccvm_offset", pos, "len", len(blob))
print("hex:")
for i in range(0, len(blob), 16):
    chunk = blob[i:i+16]
    asc = ''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)
    print(f"{i:04x}: {chunk.hex(' '):47} {asc}")

print("\nAfter header variants:")
for start in range(6, 90):
    tail = blob[start:]
    # Look for the repeating 03 01 / 04 00 01 / 05 02 / 06 02 / 0a / 08 pattern.
    score = sum(tail.count(bytes([x])) for x in (1,2,3,4,5,6,8,10))
    if start in (6,8,72,73,74,75):
        print("start", start, "tail_len", len(tail), "first64", tail[:64].hex(" "))

print("\nLikely bytecode from 0x48:")
bc = blob[0x48:]
for i in range(0, len(bc), 32):
    print(f"{i:04x}: {bc[i:i+32].hex(' ')}")

print("\nRecords split on 0a 00 00 02:")
parts = blob[0x48:].split(b"\x0a\x00\x00\x02")
for idx, part in enumerate(parts):
    print(idx, len(part), part.hex(" "))
