#!/usr/bin/env python3
import ast
import os
from collections import Counter

import solve_stage1


def load_prefix():
    chunk_dir = "solve/attempt-codex-01/stage1_chunks"
    text = "".join(
        open(os.path.join(chunk_dir, name), "r", encoding="utf-8").read()
        for name in sorted(os.listdir(chunk_dir))
        if name.startswith("chunk_") and name.endswith(".txt")
    )
    cut = text.rfind("]")
    prefix = text[:cut + 1]
    if prefix.count("[") > prefix.count("]"):
        prefix += "]"
    return ast.literal_eval(prefix)


def main():
    pairs = load_prefix()
    print("pairs", len(pairs))
    state_counts = Counter()
    mod_counts = Counter()
    jacobi_counts = Counter()
    for c, n in pairs:
        fs = []
        solve_stage1.factor(n, fs)
        fs.sort()
        p, q = fs
        mod_counts[(p % 4, q % 4)] += 1
        rp = pow(c % p, (p - 1) // 2, p)
        rq = pow(c % q, (q - 1) // 2, q)
        sp = 1 if rp == 1 else -1
        sq = 1 if rq == 1 else -1
        state_counts[(sp, sq)] += 1
        jacobi_counts[sp * sq] += 1
    print("prime_mod4", mod_counts)
    print("legendre_states", state_counts)
    print("jacobi", jacobi_counts)


if __name__ == "__main__":
    raise SystemExit(main())
