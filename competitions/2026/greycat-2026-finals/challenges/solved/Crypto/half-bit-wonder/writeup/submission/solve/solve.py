#!/usr/bin/env python3
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, QQ


CHALLENGE_DIR = Path(__file__).resolve().parents[2]
OUTPUT = CHALLENGE_DIR / "handout" / "dist-half_bit_wonder" / "output.json"


def ceil_div(n, d):
    return -((-n) // d)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def intersect_sample(intervals, q, half_q, a, z):
    out = []
    for A, B in intervals:
        n0 = (a * A + z - half_q) // q - 2
        n1 = (a * (B - 1) + z) // q + 2
        n0 = max(n0, 0)
        n1 = min(n1, a)

        for n in range(n0, n1 + 1):
            lo = ceil_div(n * q - z, a)
            hi = ceil_div(n * q + half_q - z, a)
            lo = max(lo, A)
            hi = min(hi, B)
            if lo >= hi:
                continue
            if out and lo <= out[-1][1]:
                out[-1] = (out[-1][0], max(out[-1][1], hi))
            else:
                out.append((lo, hi))
    return out


def block_interval(block, q, half_q):
    intervals = [(0, q)]
    samples = sorted((int(a), int(z)) for a, z in block["samples"])
    for a, z in samples:
        intervals = intersect_sample(intervals, q, half_q, a, z)
        if not intervals:
            raise ValueError("empty interval intersection")
    return max(intervals, key=lambda pair: pair[1] - pair[0])


def babai_nearest_plane(basis, target):
    n = len(basis)
    dim = len(target)
    bstar = []
    norms = []

    for i, b in enumerate(basis):
        v = [Fraction(x) for x in b]
        for j in range(i):
            mu = Fraction(dot(b, bstar[j]), norms[j])
            for k in range(dim):
                v[k] -= mu * bstar[j][k]
        bstar.append(v)
        norms.append(dot(v, v))

    residual = [Fraction(x) for x in target]
    for i in range(n - 1, -1, -1):
        c = Fraction(dot(residual, bstar[i]), norms[i])
        if c >= 0:
            ci = (c.numerator + c.denominator // 2) // c.denominator
        else:
            ci = -((-c.numerator + c.denominator // 2) // c.denominator)
        if ci:
            for k in range(dim):
                residual[k] -= ci * basis[i][k]

    return [target[k] - int(residual[k]) for k in range(dim)]


def recover_sk(data):
    q = int(data["q"])
    half_q = q // 2

    intervals = []
    for block in data["blocks"]:
        lo, hi = block_interval(block, q, half_q)
        intervals.append((int(block["r"]), lo, hi))

    centers = []
    scales = []
    for _, lo, hi in intervals:
        width = hi - lo
        radius = max(1, (width + 1) // 2)
        centers.append((lo + hi) // 2)
        scales.append(max(1, q // radius))

    m = len(intervals)
    rows = []
    for i in range(m):
        row = [0] * (m + 1)
        row[i] = q * scales[i]
        rows.append(row)
    rows.append([intervals[i][0] * scales[i] for i in range(m)] + [1])

    target = [centers[i] * scales[i] for i in range(m)] + [0]
    reduced = Matrix(rows).lll(delta=QQ(99, 100))
    basis = [list(map(int, reduced.row(i))) for i in range(reduced.rows)]
    closest = babai_nearest_plane(basis, target)

    candidates = [closest[-1] % q, (-closest[-1]) % q]
    for sk in candidates:
        if all(
            (int(z) + int(a) * ((int(block["r"]) * sk) % q)) % q < half_q
            for block in data["blocks"]
            for a, z in block["samples"]
        ):
            return sk, intervals
    raise ValueError("no candidate satisfied all public inequalities")


def main():
    data = json.loads(OUTPUT.read_text())
    sk, intervals = recover_sk(data)
    ciphertext = bytes.fromhex(data["ciphertext_hex"])
    stream = hashlib.shake_256(
        ("nothing to see here:" + str(sk)).encode()
    ).digest(len(ciphertext))
    flag = xor_bytes(ciphertext, stream).decode()

    print(f"sk = {sk}")
    print(f"blocks = {len(intervals)}")
    print(f"flag = {flag}")


if __name__ == "__main__":
    main()
