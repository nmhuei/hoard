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


def b(x):
    return x.to_bytes(max(1, (x.bit_length() + 7) // 8), "big")


def show(name, x):
    blob = b(x)
    print(name, "bits", x.bit_length(), "bytes", len(blob))
    print("preview", "".join(chr(c) if 32 <= c < 127 else "." for c in blob[:600]))
    for m in re.finditer(rb"NHNC\{[^}]{0,250}\}", blob):
        print("FLAG", m.group(0).decode())
    for needle in [b"NHNC", b"flag", b"stage", b"crypto"]:
        pos = blob.find(needle)
        if pos != -1:
            print("NEEDLE", needle.decode(), pos)


def main():
    pairs = ast.literal_eval(DATA.read_text())
    x, mod = crt([(c, n) for c, n in pairs])
    show("direct", x)
    show("direct_neg", mod - x)
    for count in [10, 20, 50, 100, 200, 400]:
        y, m = crt([(c, n) for c, n in pairs[:count]])
        show(f"prefix_{count}", y)


if __name__ == "__main__":
    raise SystemExit(main())
