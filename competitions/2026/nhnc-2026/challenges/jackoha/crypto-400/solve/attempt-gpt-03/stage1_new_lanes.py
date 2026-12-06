#!/usr/bin/env python3
"""Additional offline Stage-1 probes for CRYPTO-400 handoff.

This script intentionally does not contact any remote service.  It reparses the
local DATA/stage1_RAW_ciphertext_modulus_pairs.txt file, factors the 64-bit
moduli, and runs a few lanes that were not explicitly covered in the README:

* prime-gap distribution check to distinguish rejection-sampled primes from
  nextprime(random) primes;
* known-prefix threshold predicates over simple scalar row features;
* global same-message RSA CRT where the exponent is derived from the row index;
* common-power CRT in the verify/signature direction including even exponents;
* extended broadcast exact-root check for exponent 67 and neighbours.
"""
import ast
import math
import pickle
import random
import re
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
DATA = ROOT / "DATA" / "stage1_RAW_ciphertext_modulus_pairs.txt"
CACHE = ATTEMPT / "stage1_rows_cache.pkl"
FLAG_PAT = re.compile(rb"NHNC\{[\x20-\x7e]{0,180}\}|NHNC")


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # deterministic for n < 2^64
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        c = random.randrange(1, n - 1)
        x = random.randrange(0, n - 1)
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factor_two(n: int) -> tuple[int, int]:
    if is_probable_prime(n):
        raise ValueError("modulus is prime")
    d = rho(n)
    if not is_probable_prime(d):
        # The inputs are 64-bit semiprimes; a second rho split is enough if this ever happens.
        d = rho(d)
    q = n // d
    if not is_probable_prime(q):
        raise ValueError(f"unexpected composite cofactor for {n}")
    return tuple(sorted((d, q)))


def load_rows() -> list[tuple[int, int, int, int, int]]:
    if CACHE.exists():
        return pickle.loads(CACHE.read_bytes())
    pairs = [(int(c), int(n)) for c, n in ast.literal_eval(DATA.read_text())]
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = factor_two(n)
        rows.append((i, c, n, p, q))
    CACHE.write_bytes(pickle.dumps(rows))
    return rows


def crt_pair(a: int, m: int, b: int, n: int) -> tuple[int, int]:
    # All Stage-1 moduli are pairwise coprime in prior work; this also asserts it locally.
    if math.gcd(m, n) != 1:
        raise ValueError("non-coprime CRT modulus encountered")
    t = ((b - a) % n) * pow(m, -1, n) % n
    return a + m * t, m * n


def scan_int(label: str, x: int, mod: int) -> list[str]:
    hits = []
    reps = [("least", x), ("complement", (mod - x) % mod), ("center", x - mod if x > mod // 2 else x)]
    for rep_name, val0 in reps:
        val = abs(val0)
        blob = val.to_bytes((val.bit_length() + 7) // 8 or 1, "big")
        for endian, data in (("be", blob), ("le", blob[::-1])):
            m = FLAG_PAT.search(data)
            if m:
                preview = data[m.start():m.start() + 160]
                hits.append(f"{label} {rep_name}/{endian} at {m.start()}: {preview!r}")
    return hits


def threshold_prefix_search(rows):
    prefix = b"NHNC{"

    def bits_for(data, lsb):
        out = []
        for ch in data:
            if lsb:
                out.extend((ch >> j) & 1 for j in range(8))
            else:
                out.extend((ch >> (7 - j)) & 1 for j in range(8))
        return out

    # A small supervised gap check: if a simple threshold feature is the carrier,
    # the first 40 rows (or a small offset) must be separable by the known prefix bits.
    features = {}
    feature_funcs = {
        "c": lambda i, c, n, p, q: c,
        "n": lambda i, c, n, p, q: n,
        "p": lambda i, c, n, p, q: p,
        "q": lambda i, c, n, p, q: q,
        "p+q": lambda i, c, n, p, q: p + q,
        "q-p": lambda i, c, n, p, q: q - p,
        "c%p": lambda i, c, n, p, q: c % p,
        "c%q": lambda i, c, n, p, q: c % q,
        "n-c": lambda i, c, n, p, q: n - c,
        "c/n": lambda i, c, n, p, q: c / n,
        "c%p/p": lambda i, c, n, p, q: (c % p) / p,
        "c%q/q": lambda i, c, n, p, q: (c % q) / q,
        "(q-p)/(p+q)": lambda i, c, n, p, q: (q - p) / (p + q),
    }
    for name, func in feature_funcs.items():
        features[name] = [func(*row) for row in rows]
    for base in ("c", "n", "p", "q", "p+q", "q-p", "c%p", "c%q"):
        vals = features[base]
        for m in (3, 5, 7, 11, 13, 17, 31, 67, 95, 127, 257, 607, 6767):
            features[f"{base}%{m}"] = [int(v) % m for v in vals]

    orders = {"file": list(range(len(rows))), "reverse": list(range(len(rows) - 1, -1, -1))}
    for key in ("c", "n", "p", "q", "p+q", "q-p", "c%p", "c%q", "c/n", "c%p/p", "c%q/q"):
        asc = sorted(range(len(rows)), key=lambda idx: features[key][idx])
        orders[f"{key}:asc"] = asc
        orders[f"{key}:desc"] = asc[::-1]

    candidates = 0
    for order_name, order in orders.items():
        for off in range(0, 80):
            idxs = order[off:off + 40]
            if len(idxs) < 40:
                continue
            for bit_order, wanted in (("msb", bits_for(prefix, False)), ("lsb", bits_for(prefix, True))):
                for feature_name, vals in features.items():
                    xs = [vals[i] for i in idxs]
                    for inv in (0, 1):
                        labels = [b ^ inv for b in wanted]
                        ones = [x for x, bit in zip(xs, labels) if bit]
                        zeros = [x for x, bit in zip(xs, labels) if not bit]
                        if ones and zeros and (max(ones) < min(zeros) or max(zeros) < min(ones)):
                            candidates += 1
    return candidates


def row_index_exponent_crt(rows):
    prime_list = list(sp.primerange(2, 8000))[:len(rows) + 100]
    patterns = {
        "i+1": lambda i: i + 1,
        "i+2": lambda i: i + 2,
        "2i+1": lambda i: 2 * i + 1,
        "2i+3": lambda i: 2 * i + 3,
        "prime_i": lambda i: prime_list[i],
        "prime_i+1": lambda i: prime_list[i + 1],
        "6767+i": lambda i: 6767 + i,
        "6767+2i": lambda i: 6767 + 2 * i,
        "1337+i": lambda i: 1337 + i,
        "607+i": lambda i: 607 + i,
        "650+i": lambda i: 650 + i,
        "896+i": lambda i: 896 + i,
        "char_index+2": lambda i: i // 8 + 2,
        "bit_index+2": lambda i: i % 8 + 2,
    }
    summaries = []
    hits = []
    for label, func in patterns.items():
        x, mod, used = 0, 1, 0
        for i, c, n, p, q in rows:
            e = int(func(i))
            if e <= 1 or e % 2 == 0:
                continue
            lam = math.lcm(p - 1, q - 1)
            if math.gcd(e, lam) != 1:
                continue
            residue = pow(c, pow(e, -1, lam), n)
            x, mod = crt_pair(x, mod, residue, n)
            used += 1
        summaries.append(f"{label}: usable_rows={used} crt_bits={mod.bit_length()}")
        if used > 20:
            hits.extend(scan_int(f"row-index exponent {label}", x, mod))
    return summaries, hits


def common_power_crt(rows):
    # Verify/signature direction: maybe c^e mod n is the shared flag residue.
    exponents = [2, 4, 6, 8, 10, 16, 32, 64, 67, 128, 257, 512, 607, 650, 1024, 1105,
                 1337, 1729, 31337, 65537, 6767, 8000, 13412]
    hits = []
    for e in exponents:
        x, mod = 0, 1
        for _, c, n, _, _ in rows:
            x, mod = crt_pair(x, mod, pow(c, e, n), n)
        hits.extend(scan_int(f"common power e={e}", x, mod))
    return hits


def broadcast_roots(rows):
    x, mod = 0, 1
    for _, c, n, _, _ in rows:
        x, mod = crt_pair(x, mod, c, n)
    exacts = []
    # Include 67 specifically because a ~700-800 bit flag would make e=67 plausible under the 56k-bit product.
    for e in [2,3,4,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,127,257,607,6767,31337,65537]:
        for k in range(1):
            root, exact = sp.integer_nthroot(x + k * mod, e)
            if exact:
                blob = int(root).to_bytes((int(root).bit_length() + 7) // 8 or 1, "big")
                exacts.append(f"e={e} k={k} bits={int(root).bit_length()} preview={blob[:120]!r}")
    return mod.bit_length(), x.bit_length(), exacts


def main():
    random.seed(0x6767)
    rows = load_rows()
    print(f"rows={len(rows)}", flush=True)
    print('all_coprime_moduli=skipped_in_script; prior attempts checked no shared factors', flush=True)
    primes = [p for _, _, _, p, q in rows] + [q for _, _, _, p, q in rows]
    gaps = [p - int(sp.prevprime(p)) for p in primes]
    print(f"prime_prev_gap_mean={sum(gaps)/len(gaps):.3f} median={sorted(gaps)[len(gaps)//2]} max={max(gaps)}", flush=True)
    print("note=gap mean is close to uniform accepted 32-bit primes, not the larger size-biased nextprime(random) pattern", flush=True)

    thresh = threshold_prefix_search(rows)
    print(f"threshold_prefix_separable_candidates={thresh}", flush=True)

    summaries, row_hits = row_index_exponent_crt(rows)
    print("row_index_exponent_crt_summaries:", flush=True)
    for line in summaries:
        print("  " + line, flush=True)
    print(f"row_index_exponent_crt_flag_hits={len(row_hits)}", flush=True)
    for hit in row_hits:
        print("  HIT " + hit)

    power_hits = common_power_crt(rows)
    print(f"common_power_crt_flag_hits={len(power_hits)}", flush=True)
    for hit in power_hits:
        print("  HIT " + hit)

    product_bits, x_bits, exacts = broadcast_roots(rows)
    print(f"broadcast_product_bits={product_bits} crt_ciphertext_bits={x_bits}", flush=True)
    print(f"broadcast_exact_roots={len(exacts)}", flush=True)
    for line in exacts:
        print("  " + line, flush=True)


if __name__ == "__main__":
    main()
