#!/usr/bin/env python3
import ast
import math
import re
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def crt_pair(a1, m1, a2, m2):
    g = math.gcd(m1, m2)
    if (a2 - a1) % g:
        return None
    mod = m1 // g * m2
    t = ((a2 - a1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return (a1 + m1 * t) % mod, mod


def crt(congruences):
    a, m = congruences[0]
    for a2, m2 in congruences[1:]:
        nxt = crt_pair(a, m, a2, m2)
        if nxt is None:
            return None
        a, m = nxt
    return a, m


def iroot(n, e):
    lo, hi = 0, 1 << ((n.bit_length() + e - 1) // e)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if pow(mid, e) <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo, pow(lo, e) == n


def to_bytes(x):
    return x.to_bytes(max(1, (x.bit_length() + 7) // 8), "big")


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def scan(label, x):
    for suffix, blob in [("be", to_bytes(x)), ("le", to_bytes(x)[::-1])]:
        for m in re.finditer(rb"NHNC\{[^}]{0,250}\}", blob):
            print("FLAG", label, suffix, m.group(0).decode())
        for needle in [b"NHNC", b"CNHN", b"flag", b"stage"]:
            pos = blob.find(needle)
            if pos >= 0:
                print("NEEDLE", label, suffix, needle, pos, printable(blob[max(0, pos-60):pos+180]))


def main():
    pairs = ast.literal_eval(DATA.read_text())
    rows = []
    for c, n in pairs:
        fs = []
        base.factor(n, fs)
        fs.sort()
        rows.append((c, n, fs[0], fs[1]))

    direct = crt([(c, n) for c, n, _, _ in rows])
    if direct:
        x, mod = direct
        scan("direct", x)
        scan("direct_neg", mod - x)

    for e in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 257, 65537]:
        congr = []
        for c, n, p, q in rows:
            phi = (p - 1) * (q - 1)
            if math.gcd(e, phi) != 1:
                continue
            congr.append((pow(c, pow(e, -1, phi), n), n))
        if congr:
            res = crt(congr)
            if res:
                x, mod = res
                scan(f"rsa_crt_e{e}", x)
                scan(f"rsa_crt_e{e}_neg", mod - x)

    for e in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        res = crt([(c, n) for c, n, _, _ in rows])
        if res:
            x, _ = res
            root, exact = iroot(x, e)
            scan(f"broadcast_e{e}_exact{exact}", root)


if __name__ == "__main__":
    raise SystemExit(main())
