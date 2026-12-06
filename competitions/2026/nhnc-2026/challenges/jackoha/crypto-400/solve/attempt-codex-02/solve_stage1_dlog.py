#!/usr/bin/env python3
import argparse
import ast
import math
import re
from pathlib import Path

import explore_stage1_features as base_factor


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def factor_small(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def multiplicative_order(g, p):
    if math.gcd(g, p) != 1:
        return None
    order = p - 1
    for q, _ in factor_small(p - 1).items():
        while order % q == 0 and pow(g, order // q, p) == 1:
            order //= q
    return order


def bsgs(g, h, p, order):
    g %= p
    h %= p
    m = math.isqrt(order) + 1
    table = {}
    e = 1
    for j in range(m):
        table.setdefault(e, j)
        e = (e * g) % p
    factor = pow(pow(g, m, p), -1, p)
    gamma = h
    for i in range(m + 1):
        j = table.get(gamma)
        if j is not None:
            x = i * m + j
            if x < order and pow(g, x, p) == h:
                return x
        gamma = (gamma * factor) % p
    return None


def crt_pair(a1, m1, a2, m2):
    g = math.gcd(m1, m2)
    if (a2 - a1) % g:
        return None
    mod = m1 // g * m2
    t = ((a2 - a1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return (a1 + m1 * t) % mod, mod


def long_to_bytes(x):
    return x.to_bytes(max(1, (x.bit_length() + 7) // 8), "big")


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def inspect(label, x):
    blob = long_to_bytes(x)
    print(label, "bits", x.bit_length(), "bytes", len(blob), "preview", printable(blob[:220]))
    for hit in re.finditer(rb"NHNC\{[^}]{0,220}\}", blob):
        print("FLAG", hit.group(0).decode())
    for needle in [b"NHNC", b"flag", b"stage", b"crypto"]:
        pos = blob.find(needle)
        if pos >= 0:
            print("NEEDLE", needle.decode(), pos, printable(blob[max(0, pos-80):pos+220]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=120)
    ap.add_argument("--bases", default="2,3,5,7,11,13,17,19,23,29,31,37,257,65537")
    args = ap.parse_args()

    pairs = ast.literal_eval(DATA.read_text())[:args.limit]
    rows = []
    for c, n in pairs:
        fs = []
        base_factor.factor(n, fs)
        fs.sort()
        rows.append((c, n, fs[0], fs[1]))
    print("rows", len(rows))

    for g in [int(x) for x in args.bases.split(",") if x.strip()]:
        acc = (0, 1)
        used = 0
        failed = 0
        for idx, (c, n, p, q) in enumerate(rows):
            congr = []
            ok = True
            for prime in [p, q]:
                order = multiplicative_order(g, prime)
                if not order:
                    ok = False
                    break
                log = bsgs(g, c % prime, prime, order)
                if log is None:
                    ok = False
                    break
                congr.append((log, order))
            if not ok:
                failed += 1
                continue
            merged = crt_pair(congr[0][0], congr[0][1], congr[1][0], congr[1][1])
            if merged is None:
                failed += 1
                continue
            nxt = crt_pair(acc[0], acc[1], merged[0], merged[1])
            if nxt is None:
                failed += 1
                continue
            acc = nxt
            used += 1
        print("BASE", g, "used", used, "failed", failed, "mod_bits", acc[1].bit_length())
        inspect(f"base={g}:x", acc[0])
        inspect(f"base={g}:neg", acc[1] - acc[0])


if __name__ == "__main__":
    raise SystemExit(main())
