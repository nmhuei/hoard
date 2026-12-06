#!/usr/bin/env python3
from pathlib import Path

MOD = 0x88000001
OLD_TOP = 0x1fcf1

def inv(x): return pow(x, -1, MOD)

def build(target):
    c = (target * inv(OLD_TOP)) % MOD
    out = []
    def add_poly(idx, deg, coeff):
        out.extend(["1", str(idx), str(deg)])
        for i in range(deg + 1):
            out.append(str(coeff if i == 0 else 0))
    def mul(a, b):
        out.extend(["2", str(a), str(b)])
    add_poly(0, 15, 1)
    add_poly(2, 16, 1)
    for _ in range(14):
        mul(2, 0)
    add_poly(1, 0, c)
    for idx in [3, 4, 5, 6]:
        add_poly(idx, 0, 1)
    mul(0, 253)
    mul(1, 253)
    for idx in range(7, 24):
        add_poly(idx, 0, 1)
    out.append("5")
    return c, "\n".join(out) + "\n"

for target in [0x1fef1, 0x20001, 0x20801, 0x20ff1]:
    c, data = build(target)
    p = Path(f"/work/solve/attempt-codex-01/top_oversize_{target:x}.in")
    p.write_text(data)
    print(f"target={target:#x} multiplier={c:#x} input={p}")
