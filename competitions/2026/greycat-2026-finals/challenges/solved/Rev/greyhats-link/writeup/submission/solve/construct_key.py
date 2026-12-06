#!/usr/bin/env python3
import os
import random

P = 251


def lcg_bytes(seed):
    x = (seed * 2654435761 + 1) & 0xFFFFFFFF
    out = []
    for _ in range(16):
        x = (x * 6364136223846793005 + 1442695040888963407) % 4294967296
        out.append((x // 65536) % 256 % P)
    return out


def matmul(a, b):
    return [sum(a[r * 4 + i] * b[i * 4 + c] for i in range(4)) % P
            for r in range(4) for c in range(4)]


def mat_inv(m):
    a = [m[i * 4:(i + 1) * 4] + [1 if i == j else 0 for j in range(4)] for i in range(4)]
    for c in range(4):
        piv = None
        for r in range(c, 4):
            if a[r][c] % P:
                piv = r
                break
        if piv is None:
            return None
        a[c], a[piv] = a[piv], a[c]
        inv = pow(a[c][c] % P, -1, P)
        a[c] = [(v * inv) % P for v in a[c]]
        for r in range(4):
            if r == c:
                continue
            f = a[r][c] % P
            if f:
                a[r] = [(a[r][i] - f * a[c][i]) % P for i in range(8)]
    return [a[r][4 + c] for r in range(4) for c in range(4)]


def block_matrix(block, seed):
    ks = lcg_bytes(seed)
    return [((block[i] ^ ks[i]) % P) for i in range(16)]


def encode_matrix(m, seed):
    ks = lcg_bytes(seed)
    out = []
    for v, k in zip(m, ks):
        choices = [b for b in range(256) if ((b ^ k) % P) == v]
        if not choices:
            return None
        out.append(choices[0])
    return bytes(out)


def main():
    while True:
        key = os.urandom(16)
        a = [x % P for x in key]
        a_inv = mat_inv(a)
        if a_inv is None:
            continue
        m0 = block_matrix(key, 0)
        m0_inv = mat_inv(m0)
        if m0_inv is None:
            continue
        # With two 16-byte t=6 sections, length is already a multiple of 16,
        # so the bytecode does not append a padding block. Need:
        # m0 * m1 * A == I.
        m1 = matmul(m0_inv, a_inv)
        block = encode_matrix(m1, 1)
        if block is not None:
            print(key.hex())
            print(block.hex())
            return


if __name__ == "__main__":
    main()
