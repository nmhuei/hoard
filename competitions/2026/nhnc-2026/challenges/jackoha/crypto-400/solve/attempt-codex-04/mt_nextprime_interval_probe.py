#!/usr/bin/env python3
import ast
import json
import math
import random
from pathlib import Path

import z3


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
REPORT = HERE / "mt_nextprime_interval_probe_report.txt"
CACHE = HERE / "stage1_factors_for_mt.json"

N = 624
M = 397
MATRIX_A = 0x9908B0DF
UPPER_MASK = 0x80000000
LOWER_MASK = 0x7FFFFFFF
MASK32 = 0xFFFFFFFF


def is_probable_prime(n):
    if n < 2:
        return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n - 1)
        x = rng.randrange(2, n - 1)
        y = x
        for _ in range(20000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            g = math.gcd(abs(x - y), n)
            if 1 < g < n:
                return g


def factor(n, out):
    if n == 1:
        return
    if is_probable_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def prev_prime(p):
    if p <= 2:
        return 0
    x = p - 1
    if x % 2 == 0:
        x -= 1
    while x > 2 and not is_probable_prime(x):
        x -= 2
    return x


def load_rows():
    if CACHE.exists():
        return json.loads(CACHE.read_text())
    rows = []
    for i, (c, n) in enumerate(ast.literal_eval(DATA.read_text())):
        fs = []
        factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append({"i": i, "c": c, "n": n, "p": p, "q": q, "prev_p": prev_prime(p), "prev_q": prev_prime(q)})
    CACHE.write_text(json.dumps(rows, indent=2))
    return rows


def temper(x):
    y = x
    y = y ^ z3.LShR(y, 11)
    y = y ^ ((y << 7) & z3.BitVecVal(0x9D2C5680, 32))
    y = y ^ ((y << 15) & z3.BitVecVal(0xEFC60000, 32))
    y = y ^ z3.LShR(y, 18)
    return y


def twist_word(mt, i):
    y = (mt[i] & z3.BitVecVal(UPPER_MASK, 32)) | (mt[(i + 1) % N] & z3.BitVecVal(LOWER_MASK, 32))
    return mt[(i + M) % N] ^ z3.LShR(y, 1) ^ z3.If((y & z3.BitVecVal(1, 32)) == 1, z3.BitVecVal(MATRIX_A, 32), z3.BitVecVal(0, 32))


def mt_output_expr(mt, idx):
    if idx < N:
        return temper(mt[idx])
    if idx < 2 * N:
        return temper(twist_word(mt, idx - N))
    raise ValueError("probe only supports <1248 outputs")


def prime_intervals(rows):
    seqs = {}
    seqs["file_pq"] = [(r["prev_p"] + 1, r["p"]) for r in rows] + []
    # Interleave per modulus; this preserves both possible original generation orders.
    seqs["file_p_then_q"] = [iv for r in rows for iv in ((r["prev_p"] + 1, r["p"]), (r["prev_q"] + 1, r["q"]))]
    seqs["file_q_then_p"] = [iv for r in rows for iv in ((r["prev_q"] + 1, r["q"]), (r["prev_p"] + 1, r["p"]))]
    seqs["all_p_file_then_all_q"] = [(r["prev_p"] + 1, r["p"]) for r in rows] + [(r["prev_q"] + 1, r["q"]) for r in rows]
    seqs["all_q_file_then_all_p"] = [(r["prev_q"] + 1, r["q"]) for r in rows] + [(r["prev_p"] + 1, r["p"]) for r in rows]
    by_n = sorted(rows, key=lambda r: r["n"])
    seqs["sort_n_p_then_q"] = [iv for r in by_n for iv in ((r["prev_p"] + 1, r["p"]), (r["prev_q"] + 1, r["q"]))]
    seqs["sort_n_q_then_p"] = [iv for r in by_n for iv in ((r["prev_q"] + 1, r["q"]), (r["prev_p"] + 1, r["p"]))]
    return seqs


def solve_sequence(name, intervals, start, count, timeout_ms):
    mt = [z3.BitVec(f"{name}_{start}_mt_{i}", 32) for i in range(N)]
    s = z3.Solver()
    s.set("timeout", timeout_ms)
    used = intervals[start:start + count]
    for j, (lo, hi) in enumerate(used):
        out = mt_output_expr(mt, j)
        s.add(z3.UGE(out, z3.BitVecVal(lo & MASK32, 32)))
        s.add(z3.ULE(out, z3.BitVecVal(hi & MASK32, 32)))
    res = s.check()
    return str(res)


def main():
    rows = load_rows()
    seqs = prime_intervals(rows)
    lines = []
    lines.append(f"rows={len(rows)}")
    gaps = [(r["p"] - r["prev_p"], r["q"] - r["prev_q"]) for r in rows]
    flat_gaps = [g for pair in gaps for g in pair]
    lines.append(f"prime_gap_min={min(flat_gaps)} max={max(flat_gaps)} avg={sum(flat_gaps)/len(flat_gaps):.2f}")
    lines.append("Testing MT19937 outputs constrained to nextprime preimage intervals [prevprime(p)+1, p].")
    lines.append("A true nextprime(mt32()) sequence should be SAT for the correct ordering when using >624 outputs.")
    configs = []
    for seq_name, seq in seqs.items():
        for start in [0, 1, 2, 4, 8, 16, 32]:
            if start + 700 <= len(seq):
                configs.append((seq_name, start, 700, 7000))
        if len(seq) >= 896:
            configs.append((seq_name, 0, 896, 12000))
    for seq_name, start, count, timeout_ms in configs:
        res = solve_sequence(seq_name, seqs[seq_name], start, count, timeout_ms)
        lines.append(json.dumps({"sequence": seq_name, "start": start, "count": count, "timeout_ms": timeout_ms, "z3": res}))
        REPORT.write_text("\n".join(lines) + "\n")
        print(lines[-1], flush=True)
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)


if __name__ == "__main__":
    raise SystemExit(main())
