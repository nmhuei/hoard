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
    if (a2 - a1) % g != 0:
        raise ValueError("inconsistent congruences")
    l = m1 // g * m2
    t = ((a2 - a1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return (a1 + m1 * t) % l, l


def crt(congruences):
    a, m = congruences[0]
    for a2, m2 in congruences[1:]:
        a, m = crt_pair(a, m, a2, m2)
    return a, m


def long_to_bytes(x):
    return x.to_bytes(max(1, (x.bit_length() + 7) // 8), "big")


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def try_e(rows, e):
    congr = []
    skipped = 0
    for c, n, p, q in rows:
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) != 1:
            skipped += 1
            continue
        d = pow(e, -1, phi)
        congr.append((pow(c, d, n), n))
    print("e", e, "congruences", len(congr), "skipped", skipped)
    if not congr:
        return
    m, mod = crt(congr)
    for candidate in [m, mod - m]:
        blob = long_to_bytes(candidate)
        print("candidate_bits", candidate.bit_length(), "bytes", len(blob))
        print(printable(blob[:500]))
        for hit in re.finditer(rb"NHNC\{[^}]{0,200}\}", blob):
            print("FLAG", hit.group(0).decode())
        for needle in [b"NHNC", b"flag", b"crypto", b"stage"]:
            pos = blob.find(needle)
            if pos >= 0:
                print("NEEDLE", needle.decode(), "at", pos, printable(blob[max(0, pos - 80):pos + 220]))


def main():
    pairs = ast.literal_eval(DATA.read_text())
    rows = []
    for c, n in pairs:
        fs = []
        base.factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append((c, n, p, q))
    print("rows", len(rows))
    for e in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 257, 65537]:
        try_e(rows, e)


if __name__ == "__main__":
    raise SystemExit(main())
