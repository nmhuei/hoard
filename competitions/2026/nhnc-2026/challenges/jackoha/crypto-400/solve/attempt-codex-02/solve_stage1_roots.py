#!/usr/bin/env python3
import argparse
import ast
import math
import re
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def factor_small(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def primitive_root(p):
    factors = list(factor_small(p - 1))
    g = 2
    while True:
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
        g += 1


def bsgs(g, h, p):
    order = p - 1
    m = math.isqrt(order) + 1
    table = {}
    e = 1
    for j in range(m):
        table.setdefault(e, j)
        e = (e * g) % p
    factor = pow(pow(g, m, p), -1, p)
    gamma = h % p
    for i in range(m + 1):
        j = table.get(gamma)
        if j is not None:
            x = i * m + j
            if pow(g, x, p) == h % p:
                return x
        gamma = (gamma * factor) % p
    return None


def nth_roots_prime(c, e, p):
    c %= p
    if c == 0:
        return [0]
    g = primitive_root(p)
    h = bsgs(g, c, p)
    if h is None:
        return []
    mod = p - 1
    d = math.gcd(e, mod)
    if h % d:
        return []
    e1, h1, mod1 = e // d, h // d, mod // d
    k0 = (h1 * pow(e1, -1, mod1)) % mod1
    roots = sorted({pow(g, k0 + t * mod1, p) for t in range(d)})
    return roots


def crt_pair(a1, m1, a2, m2):
    g = math.gcd(m1, m2)
    if (a2 - a1) % g:
        return None
    mod = m1 // g * m2
    t = ((a2 - a1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return (a1 + m1 * t) % mod


def roots_mod_n(c, e, p, q):
    rp = nth_roots_prime(c, e, p)
    rq = nth_roots_prime(c, e, q)
    return sorted(crt_pair(a, p, b, q) for a in rp for b in rq)


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        group = bits[i:i + 8]
        b = 0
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


def scan_bits(label, bits):
    for inv in [False, True]:
        b2 = [b ^ int(inv) for b in bits]
        for off in range(8):
            for msb in [True, False]:
                blob = bits_to_bytes(b2[off:], msb)
                if b"NHNC" in blob or b"flag" in blob.lower():
                    print("HIT", label, "inv", inv, "off", off, "msb", msb, printable(blob))


def render(label, bits):
    for w in [16, 28, 32, 56]:
        print("RENDER", label, "w", w)
        for i in range(0, min(len(bits), w * 16), w):
            print("".join("#" if b else " " for b in bits[i:i + w]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=896)
    args = ap.parse_args()
    pairs = ast.literal_eval(DATA.read_text())[:args.limit]
    rows = []
    for c, n in pairs:
        fs = []
        base.factor(n, fs)
        fs.sort()
        rows.append((c, n, fs[0], fs[1]))
    print("rows", len(rows))

    for e in [2, 3, 5, 7, 11, 13]:
        root_sets = []
        for idx, (c, n, p, q) in enumerate(rows):
            rs = roots_mod_n(c, e, p, q)
            root_sets.append((n, rs))
            if idx % 100 == 0:
                print("progress", e, idx, len(rs), flush=True)
        counts = {}
        for _, rs in root_sets:
            counts[len(rs)] = counts.get(len(rs), 0) + 1
        print("E", e, "root_count_distribution", sorted(counts.items()))
        small_unique = []
        small_any = []
        for n, rs in root_sets:
            small = [r for r in rs if r < 256]
            small_unique.append(small[0] if len(small) == 1 else ord("."))
            small_any.append(small[0] if small else ord("."))
        for name, vals in [("small_unique", small_unique), ("small_any", small_any)]:
            blob = bytes(vals)
            print("E", e, name, "printable", sum(32 <= b < 127 for b in blob), "preview", printable(blob[:200]))
            for m in re.finditer(rb"NHNC\{[^}]{0,220}\}", blob):
                print("FLAG", m.group(0).decode())
        bitstreams = {
            "has_root": [1 if rs else 0 for _, rs in root_sets],
            "root_count_parity": [len(rs) & 1 for _, rs in root_sets],
            "has_small": [1 if any(r < 256 for r in rs) else 0 for _, rs in root_sets],
            "min_parity": [(min(rs) & 1) if rs else 0 for _, rs in root_sets],
            "min_half": [1 if rs and min(rs) > n // 2 else 0 for n, rs in root_sets],
        }
        for name, bits in bitstreams.items():
            scan_bits(f"e={e}:{name}", bits)
        render(f"e={e}:has_root", bitstreams["has_root"])


if __name__ == "__main__":
    raise SystemExit(main())
