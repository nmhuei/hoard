#!/usr/bin/env python3
import ast
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def crt_pair(a1, m1, a2, m2):
    g = math.gcd(m1, m2)
    if (a2 - a1) % g:
        raise ValueError("inconsistent")
    mod = m1 // g * m2
    t = ((a2 - a1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return (a1 + m1 * t) % mod, mod


def crt(congruences):
    a, m = congruences[0]
    for a2, m2 in congruences[1:]:
        a, m = crt_pair(a, m, a2, m2)
    return a, m


def iroot(n, e):
    if n < 0:
        raise ValueError("negative")
    lo, hi = 0, 1 << ((n.bit_length() + e - 1) // e)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if pow(mid, e) <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo, pow(lo, e) == n


def long_to_bytes(x):
    return x.to_bytes(max(1, (x.bit_length() + 7) // 8), "big")


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def inspect(label, m, exact):
    blob = long_to_bytes(m)
    print(label, "exact", exact, "bits", m.bit_length(), "bytes", len(blob))
    print(printable(blob[:500]))
    for hit in re.finditer(rb"NHNC\{[^}]{0,200}\}", blob):
        print("FLAG", hit.group(0).decode())
    for needle in [b"NHNC", b"flag", b"crypto", b"stage"]:
        pos = blob.find(needle)
        if pos >= 0:
            print("NEEDLE", needle.decode(), "at", pos, printable(blob[max(0, pos - 80):pos + 220]))


def main():
    pairs = ast.literal_eval(DATA.read_text())
    print("pairs", len(pairs))
    for e in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        for count in [e, min(len(pairs), 2 * e), min(len(pairs), 10 * e), len(pairs)]:
            congr = [(c, n) for c, n in pairs[:count]]
            x, mod = crt(congr)
            root, exact = iroot(x, e)
            inspect(f"e={e}:first={count}", root, exact)


if __name__ == "__main__":
    raise SystemExit(main())
