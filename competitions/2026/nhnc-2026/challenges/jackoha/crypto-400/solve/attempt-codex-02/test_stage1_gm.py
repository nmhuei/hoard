#!/usr/bin/env python3
import ast
import math
from pathlib import Path

import explore_stage1_features as base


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


def score(blob):
    if not blob:
        return 0.0
    good = sum((32 <= b < 127) or b in (9, 10, 13) for b in blob)
    charset = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_:-=+/ ")
    common = sum(b in charset for b in blob)
    return good / len(blob) + 0.25 * common / len(blob)


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    rows = []
    for i, (c, n) in enumerate(pairs):
        fs = []
        base.factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append((i, c, n, p, q, base.legendre(c, p), base.legendre(c, q)))
    return rows


def candidate_as():
    vals = []
    for a in range(-1000, 1001):
        if a not in (-1, 0, 1):
            vals.append(a)
    for a in [2, -2, 3, -3, 5, -5, 7, -7, 11, -11, 13, -13, 17, -17, 19, -19, 23, -23, 257, -257, 65537, -65537]:
        if a not in vals and a not in (-1, 0, 1):
            vals.append(a)
    return vals


def main():
    rows = load_rows()
    print("rows", len(rows))
    ranked = []
    for a in candidate_as():
        bits = []
        unknown = 0
        ambiguous = 0
        conflict_examples = []
        for i, c, n, p, q, lc_p, lc_q in rows:
            state = (lc_p, lc_q)
            astate = (base.legendre(a, p), base.legendre(a, q))
            zero = state == (1, 1)
            one = state == astate
            if zero and one:
                ambiguous += 1
                bits.append(0)
            elif zero:
                bits.append(0)
            elif one:
                bits.append(1)
            else:
                unknown += 1
                if len(conflict_examples) < 3:
                    conflict_examples.append((i, state, astate, p % 8, q % 8))
                bits.append(0)
        if unknown <= 10:
            for fill in [0, 1]:
                filled = bits[:]
                if unknown:
                    # Keep a deterministic placeholder stream; low-unknown candidates are printed for manual follow-up.
                    pass
                for invert in [False, True]:
                    b2 = [b ^ int(invert) for b in filled]
                    for rev in [False, True]:
                        b3 = list(reversed(b2)) if rev else b2
                        for off in range(8):
                            for msb in [True, False]:
                                blob = bits_to_bytes(b3[off:], msb)
                                label = f"a={a}:unknown={unknown}:ambig={ambiguous}:invert={invert}:rev={rev}:off={off}:msb={msb}"
                                if b"NHNC" in blob or b"flag" in blob.lower() or b"{" in blob:
                                    print("HIT", label, printable(blob))
                                ranked.append((score(blob), label, printable(blob[:160]), conflict_examples))
        ranked.append((-unknown / len(rows), f"a={a}:unknown={unknown}:ambig={ambiguous}", "", conflict_examples))

    print("BEST")
    for sc, label, preview, conflicts in sorted(ranked, reverse=True)[:80]:
        print(f"{sc:.4f} {label} {preview} conflicts={conflicts}")


if __name__ == "__main__":
    raise SystemExit(main())
