#!/usr/bin/env python3
import ast
import math
from collections import Counter
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def main():
    rows = []
    for i, (c, n) in enumerate(ast.literal_eval(DATA.read_text())):
        fs = []
        base.factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append((i, c, n, p, q))

    print("rows", len(rows))
    for expr_name, func in [
        ("c_mod_p", lambda c, n, p, q: c % p),
        ("c_mod_q", lambda c, n, p, q: c % q),
        ("c_minus_p", lambda c, n, p, q: abs(c - p)),
        ("c_minus_q", lambda c, n, p, q: abs(c - q)),
        ("c_minus_sum", lambda c, n, p, q: abs(c - (p + q))),
        ("c_minus_diff", lambda c, n, p, q: abs(c - (q - p))),
        ("c_xor_p", lambda c, n, p, q: c ^ p),
        ("c_xor_q", lambda c, n, p, q: c ^ q),
        ("c_div_p", lambda c, n, p, q: c // p),
        ("c_div_q", lambda c, n, p, q: c // q),
    ]:
        vals = [func(c, n, p, q) for _, c, n, p, q in rows]
        small = [(i, v) for (i, *_), v in zip(rows, vals) if v < 256]
        print(expr_name, "small_count", len(small), "first", small[:20])
        print(expr_name, "lowbyte_counts", Counter(v & 0xff for v in vals).most_common(10))

    # Test simple affine forms over low bytes for printable streams.
    streams = {}
    for name, func in [
        ("c", lambda c, n, p, q: c),
        ("n", lambda c, n, p, q: n),
        ("p", lambda c, n, p, q: p),
        ("q", lambda c, n, p, q: q),
        ("sum", lambda c, n, p, q: p + q),
        ("diff", lambda c, n, p, q: q - p),
        ("cp", lambda c, n, p, q: c % p),
        ("cq", lambda c, n, p, q: c % q),
        ("cdivp", lambda c, n, p, q: c // p),
        ("cdivq", lambda c, n, p, q: c // q),
    ]:
        streams[name] = [func(c, n, p, q) & 0xff for _, c, n, p, q in rows]

    def score(bs):
        return sum(32 <= b < 127 for b in bs), bytes(bs)

    ranked = []
    keys = list(streams)
    for a in keys:
        ranked.append((score(streams[a])[0], a, score(streams[a])[1]))
    for a in keys:
        for b in keys:
            if a >= b:
                continue
            for op, vals in [
                ("xor", [x ^ y for x, y in zip(streams[a], streams[b])]),
                ("add", [(x + y) & 0xff for x, y in zip(streams[a], streams[b])]),
                ("sub", [(x - y) & 0xff for x, y in zip(streams[a], streams[b])]),
            ]:
                sc, blob = score(vals)
                ranked.append((sc, f"{a}_{op}_{b}", blob))
    print("TOP_LOWBYTE")
    for sc, name, blob in sorted(ranked, reverse=True)[:40]:
        prev = "".join(chr(x) if 32 <= x < 127 else "." for x in blob[:160])
        print(sc, name, prev)


if __name__ == "__main__":
    raise SystemExit(main())
