#!/usr/bin/env python3
from pathlib import Path

wasm = Path("solve/attempt-codex-01/current_instance/auth_34199.wasm").read_bytes()
p = wasm.index(b"CCVM1@")
d = wasm[p+9:p+73]
a, b = d[:32], d[32:]

def emit(label, x):
    print(label, x.hex(), repr(x))
    if b"NHNC{" in x:
        print("FOUND_SUBSTRING", label)

emit("a", a)
emit("b", b)
emit("a_xor_b", bytes(x ^ y for x, y in zip(a, b)))
emit("a_add_b", bytes((x + y) & 255 for x, y in zip(a, b)))
emit("a_sub_b", bytes((x - y) & 255 for x, y in zip(a, b)))
emit("b_sub_a", bytes((y - x) & 255 for x, y in zip(a, b)))
emit("a_xor_rev_b", bytes(x ^ y for x, y in zip(a, b[::-1])))
for k in range(256):
    x = bytes(c ^ k for c in d)
    if b"NHNC{" in x:
        emit(f"single_xor_{k}", x)

# Try little-endian u32 relationships between halves.
wa = [int.from_bytes(a[i:i+4], "little") for i in range(0, 32, 4)]
wb = [int.from_bytes(b[i:i+4], "little") for i in range(0, 32, 4)]
for op_name, op in [
    ("xor", lambda x,y: x ^ y),
    ("add", lambda x,y: (x + y) & 0xffffffff),
    ("sub", lambda x,y: (x - y) & 0xffffffff),
    ("sub_rev", lambda x,y: (y - x) & 0xffffffff),
]:
    out = b"".join(op(x, y).to_bytes(4, "little") for x, y in zip(wa, wb))
    emit("u32_" + op_name, out)
