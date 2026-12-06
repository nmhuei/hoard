#!/usr/bin/env python3
from __future__ import annotations

import argparse
from random import SystemRandom

from sympy import isprime


rand = SystemRandom()


def make_prime(bits: int) -> int:
    while True:
        x = rand.getrandbits(bits)
        x |= 1 << (bits - 1)
        x |= 3
        if isprime(x):
            return x


def add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        slope = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        slope = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (slope * slope - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return x3, y3


def random_point(a, b, p):
    while True:
        x = rand.randrange(1, p)
        y2 = (x * x * x + a * x + b) % p
        if y2 != 0 and pow(y2, (p - 1) // 2, p) == 1:
            y = pow(y2, (p + 1) // 4, p)
            if rand.getrandbits(1):
                y = (-y) % p
            return x, y


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--bits", type=int, default=96)
    ap.add_argument("--d-bits", type=int, default=30)
    ap.add_argument("--k", type=int, default=8)
    args = ap.parse_args()

    p = make_prime(args.bits)
    while True:
        a = rand.randrange(1, p)
        b = rand.randrange(1, p)
        if (4 * a * a * a + 27 * b * b) % p != 0:
            break

    while True:
        g = random_point(a, b, p)
        u = random_point(a, b, p)
        points = [u]
        for _ in range(args.k - 1):
            u = add(u, g, a, p)
            if u is None:
                break
            points.append(u)
        if len(points) == args.k and len({P[0] for P in points}) == args.k:
            break

    Delta = 1 << args.d_bits
    states = []
    errors = []
    for x, _ in points:
        while True:
            e = rand.randrange(-Delta, Delta + 1)
            shown = x - e
            if 0 <= shown < p:
                states.append(shown)
                errors.append(e)
                break

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(f"p = {p!r}\n")
        f.write(f"a = {a!r}\n")
        f.write(f"b = {b!r}\n")
        f.write(f"Delta = {Delta!r}\n")
        f.write(f"G = {g!r}\n")
        f.write(f"states = {states!r}\n")
        f.write(f"x0 = {points[0][0]!r}\n")
        f.write(f"errors = {errors!r}\n")


if __name__ == "__main__":
    main()
