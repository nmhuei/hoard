#!/usr/bin/env python3
from __future__ import annotations

import itertools
from pathlib import Path

line = Path("solve/attempt-codex-01/current_instance/team_mask_34199.txt").read_text().splitlines()[0]
digest = bytes.fromhex(line.split(" digest=", 1)[1])
payload = b"A" * 48

records = [
    (0, 4, 0, 1, 7, 0),
    (7, 11, 2, 3, 8, 4),
    (14, 18, 4, 5, 9, 8),
    (21, 25, 6, 7, 10, 12),
    (28, 32, 8, 9, 11, 16),
    (35, 39, 10, 11, 12, 20),
    (42, 46, 12, 13, 13, 24),
    (1, 5, 14, 15, 14, 28),
]


def rol32(x, n):
    n &= 31
    return ((x << n) | (x >> (32 - n))) & 0xffffffff


def ror32(x, n):
    n &= 31
    return ((x >> n) | (x << (32 - n))) & 0xffffffff


binops = {
    "xor": lambda a, b: a ^ b,
    "add": lambda a, b: (a + b) & 0xffffffff,
    "sub": lambda a, b: (a - b) & 0xffffffff,
    "subr": lambda a, b: (b - a) & 0xffffffff,
    "or": lambda a, b: a | b,
}
immops = {
    "shl": lambda a, n: (a << n) & 0xffffffff,
    "rol": rol32,
    "ror": ror32,
    "mul": lambda a, n: (a * n) & 0xffffffff,
    "add": lambda a, n: (a + n) & 0xffffffff,
    "xor": lambda a, n: a ^ n,
    "id": lambda a, n: a,
}
unops = {
    "id": lambda a: a,
    "shl8": lambda a: (a << 8) & 0xffffffff,
    "shl16": lambda a: (a << 16) & 0xffffffff,
    "shl24": lambda a: (a << 24) & 0xffffffff,
    "not": lambda a: a ^ 0xffffffff,
}


def target(off, name):
    base = 32 if name.endswith("32") else 0
    order = "big" if name.startswith("be") else "little"
    return int.from_bytes(digest[base+off:base+off+4], order)


def main():
    out = []
    for op4n, op4 in binops.items():
        for op5n, op5 in binops.items():
            for op6n, op6 in immops.items():
                for op10n, op10 in unops.items():
                    for op0n, op0 in binops.items():
                        for tname in ["le", "be", "le32", "be32"]:
                            proof = [None] * 16
                            ok = True
                            for pa, pb, qa, qb, imm, outoff in records:
                                tv = target(outoff, tname)
                                matches = []
                                for x in range(256):
                                    for y in range(256):
                                        r0 = op4(payload[pa], x)
                                        r2 = op5(payload[pb], y)
                                        r2 = op6(r2, imm)
                                        r0 = op10(r0)
                                        got = op0(r0, r2) & 0xffffffff
                                        if got == tv:
                                            matches.append((x, y))
                                            if len(matches) > 1:
                                                break
                                    if len(matches) > 1:
                                        break
                                if len(matches) != 1:
                                    ok = False
                                    break
                                proof[qa], proof[qb] = matches[0]
                            if ok and all(v is not None for v in proof):
                                b = bytes(proof)
                                out.append((op4n, op5n, op6n, op10n, op0n, tname, b))
    for item in out[:200]:
        *names, b = item
        printable = ''.join(chr(c) if 32 <= c < 127 else '.' for c in b)
        print("CAND", names, b.hex(), printable)
    print("total", len(out))


if __name__ == "__main__":
    main()
