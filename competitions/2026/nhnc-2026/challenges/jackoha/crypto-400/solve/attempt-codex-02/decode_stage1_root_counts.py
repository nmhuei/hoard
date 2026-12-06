#!/usr/bin/env python3
import ast
import itertools
import re
from pathlib import Path

import explore_stage1_features as base
import solve_stage1_roots as roots


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        b = 0
        group = bits[i:i + 8]
        if msb:
            for bit in group:
                b = (b << 1) | bit
        else:
            for j, bit in enumerate(group):
                b |= bit << j
        out.append(b)
    return bytes(out)


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def scan(label, bits):
    for inv in [False, True]:
        b2 = [b ^ int(inv) for b in bits]
        for off in range(8):
            for msb in [True, False]:
                blob = bits_to_bytes(b2[off:], msb)
                if b"NHNC" in blob or b"flag" in blob.lower():
                    print("HIT", label, "inv", inv, "off", off, "msb", msb, printable(blob))
                for m in re.finditer(rb"NHNC\{[^}]{0,220}\}", blob):
                    print("FLAG", label, m.group(0).decode())


def main():
    rows = []
    for c, n in ast.literal_eval(DATA.read_text()):
        fs = []
        base.factor(n, fs)
        fs.sort()
        rows.append((c, fs[0], fs[1]))

    for e in [3, 5, 7, 11, 13]:
        counts = []
        for i, (c, p, q) in enumerate(rows):
            counts.append(len(roots.roots_mod_n(c, e, p, q)))
            if i % 100 == 0:
                print("progress", e, i, flush=True)
        cats = sorted(set(counts))
        print("E", e, "cats", cats)
        if len(cats) <= 6:
            for mask in range(1 << len(cats)):
                mp = {cat: (mask >> j) & 1 for j, cat in enumerate(cats)}
                scan(f"e={e}:bitmask={mask}", [mp[x] for x in counts])
        if len(cats) <= 4:
            for values in itertools.product(range(4), repeat=len(cats)):
                mp = dict(zip(cats, values))
                bits = []
                for x in counts:
                    v = mp[x]
                    bits.extend([(v >> 1) & 1, v & 1])
                scan(f"e={e}:2bit={values}", bits)


if __name__ == "__main__":
    raise SystemExit(main())
