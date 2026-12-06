#!/usr/bin/env python3
from collections import Counter


p = 607
a = 2
b = 3
O = None


def inv(x):
    return pow(x % p, -1, p)


def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        m = (3 * x1 * x1 + a) * inv(2 * y1) % p
    else:
        m = (y2 - y1) * inv(x2 - x1) % p
    x3 = (m * m - x1 - x2) % p
    y3 = (m * (x1 - x3) - y1) % p
    return (x3, y3)


def mul(n, P):
    R = None
    Q = P
    while n:
        if n & 1:
            R = add(R, Q)
        Q = add(Q, Q)
        n >>= 1
    return R


def order(P):
    R = None
    for k in range(1, 1000):
        R = add(R, P)
        if R is None:
            return k
    raise RuntimeError("order search failed")


def points():
    for x in range(p):
        rhs = (x * x * x + a * x + b) % p
        for y in range(p):
            if y * y % p == rhs:
                yield (x, y)


def main():
    pts = list(points())
    print("curve_order", len(pts) + 1)
    rows = []
    for P in pts:
        rows.append((order(P), P))
    counts = Counter(o for o, _ in rows)
    print("order_counts", sorted(counts.items()))
    print("max_order", max(rows))
    for target in [2, 5, 10, 13, 25, 26, 50, 65, 130, 325, 650]:
        sample = [P for o, P in rows if o == target][:5]
        print("order_sample", target, sample)
    for o, P in sorted(rows, reverse=True)[:20]:
        print("candidate", P, "order", o, "check", mul(o, P))


if __name__ == "__main__":
    raise SystemExit(main())
