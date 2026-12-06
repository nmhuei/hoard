#!/usr/bin/env python3
import ast
import itertools
import math
import random
import re
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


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
        d //= 2
        r += 1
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
        for _ in range(20000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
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


def legendre(a, p):
    v = pow(a % p, (p - 1) // 2, p)
    return 1 if v == 1 else -1 if v == p - 1 else 0


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    usable = len(bits) - (len(bits) % 8)
    for i in range(0, usable, 8):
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


def printable(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def score(blob):
    if not blob:
        return 0.0
    printable_count = sum((32 <= b < 127) or b in (9, 10, 13) for b in blob)
    letters = sum(chr(b) in " etaoinshrdluETAOINSHRDLUNHNC{}_0123456789-" for b in blob if 32 <= b < 127)
    braces = sum(chr(b) in "{}_" for b in blob if 32 <= b < 127)
    return printable_count / len(blob) + 0.20 * letters / len(blob) + 0.10 * braces / len(blob)


def all_int_bytes(values, width=None):
    out = []
    for x in values:
        if x is None:
            continue
        if width is None:
            width_x = max(1, (x.bit_length() + 7) // 8)
        else:
            width_x = width
        out.append(int(x).to_bytes(width_x, "big", signed=False))
    return b"".join(out)


def report_blob(label, blob, ranked):
    for pat in [b"NHNC", b"flag", b"FLAG", b"crypto", b"{"]:
        pos = blob.find(pat)
        if pos >= 0:
            start = max(0, pos - 80)
            end = min(len(blob), pos + 220)
            print("HIT", label, printable(blob[start:end]))
    ranked.append((score(blob), label, printable(blob[:180])))


def main():
    pairs = ast.literal_eval(DATA.read_text())
    rows = []
    for i, (c, n) in enumerate(pairs):
        fs = []
        factor(n, fs)
        fs.sort()
        p, q = fs
        phi = (p - 1) * (q - 1)
        rows.append({
            "i": i,
            "c": c,
            "n": n,
            "p": p,
            "q": q,
            "phi": phi,
            "lam": math.lcm(p - 1, q - 1),
            "sum": p + q,
            "diff": q - p,
            "xor": p ^ q,
            "cp": c % p,
            "cq": c % q,
            "lp": legendre(c, p),
            "lq": legendre(c, q),
        })
    print("pairs", len(rows))
    print("n_bits", Counter(r["n"].bit_length() for r in rows))
    print("p_bits", Counter(r["p"].bit_length() for r in rows).most_common())
    print("q_bits", Counter(r["q"].bit_length() for r in rows).most_common())
    print("lp_lq", Counter((r["lp"], r["lq"]) for r in rows))
    print("mod4", Counter((r["p"] % 4, r["q"] % 4) for r in rows).most_common())

    ranked = []
    order_specs = {
        "orig": rows,
        "rev": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_sum": sorted(rows, key=lambda r: r["sum"]),
        "sort_diff": sorted(rows, key=lambda r: r["diff"]),
        "sort_cp": sorted(rows, key=lambda r: r["cp"]),
        "sort_cq": sorted(rows, key=lambda r: r["cq"]),
    }

    bit_features = {}
    for name, ordered in order_specs.items():
        bit_features[f"{name}:jacobi"] = [0 if r["lp"] * r["lq"] == 1 else 1 for r in ordered]
        bit_features[f"{name}:lp"] = [0 if r["lp"] == 1 else 1 for r in ordered]
        bit_features[f"{name}:lq"] = [0 if r["lq"] == 1 else 1 for r in ordered]
        bit_features[f"{name}:lp_xor_lq"] = [0 if r["lp"] == r["lq"] else 1 for r in ordered]
        for field in ["c", "n", "p", "q", "sum", "diff", "xor", "cp", "cq"]:
            bit_features[f"{name}:{field}_parity"] = [r[field] & 1 for r in ordered]
            bit_features[f"{name}:{field}_bit1"] = [(r[field] >> 1) & 1 for r in ordered]
            bit_features[f"{name}:{field}_bit2"] = [(r[field] >> 2) & 1 for r in ordered]

    for label, bits0 in bit_features.items():
        for invert in [False, True]:
            bits = [b ^ int(invert) for b in bits0]
            for offset in range(8):
                sliced = bits[offset:]
                for msb in [True, False]:
                    blob = bits_to_bytes(sliced, msb=msb)
                    report_blob(f"{label}:inv={invert}:off={offset}:msb={msb}", blob, ranked)

    for order_name, ordered in order_specs.items():
        for field in ["c", "n", "p", "q", "sum", "diff", "xor", "cp", "cq", "phi", "lam"]:
            vals = [r[field] for r in ordered]
            for width in [1, 2, 4, 8, None]:
                if width is not None:
                    blob = bytes(v & 0xff for v in vals) if width == 1 else b"".join((v & ((1 << (8 * width)) - 1)).to_bytes(width, "big") for v in vals)
                    report_blob(f"{order_name}:{field}:low{width}", blob, ranked)
                    blob_le = b"".join((v & ((1 << (8 * width)) - 1)).to_bytes(width, "little") for v in vals)
                    report_blob(f"{order_name}:{field}:low{width}le", blob_le, ranked)
                else:
                    report_blob(f"{order_name}:{field}:minimal", all_int_bytes(vals), ranked)

    # Test whether a per-row RSA exponent is hidden in common small choices.
    for e in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 65537]:
        one = []
        joined = []
        ok = 0
        for r in rows:
            if math.gcd(e, r["phi"]) != 1:
                one.append(ord("."))
                joined.append(b"?")
                continue
            m = pow(r["c"], pow(e, -1, r["phi"]), r["n"])
            ok += 1
            one.append(m if 0 <= m < 256 else ord("."))
            joined.append(m.to_bytes(max(1, (m.bit_length() + 7) // 8), "big"))
        report_blob(f"rsa_e={e}:onebyte:ok={ok}", bytes(one), ranked)
        report_blob(f"rsa_e={e}:joined:ok={ok}", b"".join(joined), ranked)

    print("TOP_TEXTY_BLOBS")
    for sc, label, preview in sorted(ranked, reverse=True)[:60]:
        print(f"{sc:.4f} {label} {preview}")


if __name__ == "__main__":
    raise SystemExit(main())
