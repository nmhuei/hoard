#!/usr/bin/env python3
import ast
import math
import random
import sys
from collections import Counter


DATA = "solve/attempt-codex-01/stage1_output.txt"


def is_probable_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        r += 1
        d //= 2
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n - 1)
        x = rng.randrange(2, n - 1)
        y = x
        d = 1
        for _ in range(10000):
            x = (pow(x, 2, n) + c) % n
            y = (pow(y, 2, n) + c) % n
            y = (pow(y, 2, n) + c) % n
            d = math.gcd(abs(x - y), n)
            if d != 1:
                break
        if 1 < d < n:
            return d


def factor(n, out):
    if n == 1:
        return
    if is_probable_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def long_to_bytes(n):
    return n.to_bytes(max(1, (n.bit_length() + 7) // 8), "big")


def printable(bs):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in bs)


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        b = 0
        group = bits[i:i + 8]
        if msb:
            for bit in group:
                b = (b << 1) | bit
        else:
            for j, bit in enumerate(group):
                b |= bit << j
        out.append(b)
    return bytes(out)


def printable_score(blob):
    if not blob:
        return 0.0
    good = sum((32 <= b < 127) or b in (9, 10, 13) for b in blob)
    common = sum(chr(b) in " etaoinshrdluETAOINSHRDLU{}_-" for b in blob if 32 <= b < 127)
    return good / len(blob) + 0.15 * common / len(blob)


def main():
    text = open(DATA, "r", encoding="utf-8").read()
    pairs = ast.literal_eval(text)
    print("pairs", len(pairs), "text_len", len(text))
    ns = [n for _, n in pairs]
    print("n_bits", Counter(n.bit_length() for n in ns).most_common(10))
    gcd_hits = []
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            g = math.gcd(ns[i], ns[j])
            if 1 < g < ns[i] and 1 < g < ns[j]:
                gcd_hits.append((i, j, g))
                if len(gcd_hits) >= 10:
                    break
        if len(gcd_hits) >= 10:
            break
    print("gcd_hits", gcd_hits[:10])

    facts = []
    for idx, (c, n) in enumerate(pairs):
        fs = []
        factor(n, fs)
        fs.sort()
        facts.append((c, n, fs))
        if idx % 100 == 0:
            print("factored", idx, fs, flush=True)
    print("factor_shape", Counter(tuple(len(str(p)) for p in fs) for _, _, fs in facts).most_common(10))

    for e in [3, 5, 17, 257, 65537]:
        joined = []
        one = []
        ints = []
        ok = 0
        for c, n, fs in facts:
            phi = n
            for p in fs:
                phi = phi // p * (p - 1)
            if math.gcd(e, phi) != 1:
                joined.append(b"?")
                one.append(ord("."))
                ints.append(None)
                continue
            d = pow(e, -1, phi)
            m = pow(c, d, n)
            ints.append(m)
            joined.append(long_to_bytes(m))
            one.append(m if 0 <= m < 256 else ord("."))
            ok += 1
        joined_b = b"".join(joined)
        one_b = bytes(one)
        print("E", e, "ok", ok)
        print("joined", printable(joined_b)[:2000])
        print("one", printable(one_b)[:2000])
        for label, blob in [("joined", joined_b), ("one", one_b)]:
            pos = blob.find(b"NHNC")
            if pos != -1:
                print("FOUND", e, label, printable(blob[max(0, pos-20):pos+200]))

    qr_bits = []
    qr_states = []
    for c, n, fs in facts:
        if len(fs) != 2:
            qr_bits.append(0)
            qr_states.append(0)
            continue
        p, q = fs
        rp = pow(c % p, (p - 1) // 2, p)
        rq = pow(c % q, (q - 1) // 2, q)
        state = (0 if rp == 1 else 2) | (0 if rq == 1 else 1)
        qr_states.append(state)
        bit = 0 if rp == 1 and rq == 1 else 1
        qr_bits.append(bit)
    for invert in [False, True]:
        bits = [b ^ int(invert) for b in qr_bits]
        for msb in [True, False]:
            blob = bits_to_bytes(bits, msb=msb)
            label = f"qr_invert={invert}_msb={msb}"
            print(label, printable(blob)[:2000])
            pos = blob.find(b"NHNC")
            if pos != -1:
                print("FOUND", label, printable(blob[max(0, pos-20):pos+200]))

    ranked = []
    for mapping in range(16):
        bits0 = [(mapping >> st) & 1 for st in qr_states]
        for invert in [False, True]:
            bits = [b ^ int(invert) for b in bits0]
            for offset in range(8):
                sliced = bits[offset:]
                for msb in [True, False]:
                    blob = bits_to_bytes(sliced, msb=msb)
                    label = f"map={mapping:04b}_invert={invert}_offset={offset}_msb={msb}"
                    pos = blob.find(b"NHNC")
                    if pos != -1:
                        print("FOUND", label, printable(blob[max(0, pos-20):pos+200]))
                    ranked.append((printable_score(blob), label, printable(blob[:160])))
    print("QR_TOP")
    for score, label, preview in sorted(ranked, reverse=True)[:20]:
        print(f"{score:.3f}", label, preview)


if __name__ == "__main__":
    raise SystemExit(main())
