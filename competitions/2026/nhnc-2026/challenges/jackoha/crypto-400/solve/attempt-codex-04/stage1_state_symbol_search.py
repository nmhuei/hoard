#!/usr/bin/env python3
import ast
import itertools
import json
import math
import random
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
REPORT = HERE / "stage1_state_symbol_search_report.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"

STATE_INDEX = {(1, 1): 0, (1, -1): 1, (-1, 1): 2, (-1, -1): 3}


def is_probable_prime(n):
    if n < 2:
        return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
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
            x = (x * x) % n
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
        for _ in range(20000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            g = math.gcd(abs(x - y), n)
            if 1 < g < n:
                return g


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


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cached = None
    if FACTORS.exists():
        try:
            cached = {r["i"]: r for r in json.loads(FACTORS.read_text())}
        except Exception:
            cached = None
    rows = []
    for i, (c, n) in enumerate(pairs):
        if cached and i in cached:
            p, q = cached[i]["p"], cached[i]["q"]
        else:
            fs = []
            factor(n, fs)
            fs.sort()
            p, q = fs
        st = STATE_INDEX[(legendre(c, p), legendre(c, q))]
        rows.append({"i": i, "c": c, "n": n, "p": p, "q": q, "sum": p + q, "diff": q - p, "state": st})
    return rows


def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        v = 0
        for b in bits[i:i + 8]:
            v = (v << 1) | b
        out.append(v)
    return bytes(out)


def printable(blob, limit=220):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0.0
    printable_count = sum((32 <= b <= 126) or b in (9, 10, 13) for b in blob)
    flagset = set(b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-")
    flaggy = sum(b in flagset for b in blob)
    return printable_count / len(blob) + 0.25 * flaggy / len(blob)


def symbol_bits(sym, order):
    if order == "msb":
        return [(sym >> 1) & 1, sym & 1]
    return [sym & 1, (sym >> 1) & 1]


def decode_base4_text(symbols, alphabet):
    # Three base-4 symbols make a 6-bit value; map through common base64-ish alphabets.
    out = []
    usable = len(symbols) - len(symbols) % 3
    for i in range(0, usable, 3):
        v = symbols[i] * 16 + symbols[i + 1] * 4 + symbols[i + 2]
        out.append(alphabet[v])
    return bytes(out)


def main():
    rows = load_rows()
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_sum": sorted(rows, key=lambda r: r["sum"]),
        "sort_diff": sorted(rows, key=lambda r: r["diff"]),
    }
    alphabets = {
        "b64std": b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",
        "b64url": b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_",
        "print64": bytes(range(32, 96)),
    }
    records = []
    hits = []
    for oname, ordered in orders.items():
        states0 = [r["state"] for r in ordered]
        for perm in itertools.permutations(range(4)):
            symbols = [perm[s] for s in states0]
            for reverse in [False, True]:
                syms = list(reversed(symbols)) if reverse else symbols
                for bit_order in ["msb", "lsb"]:
                    bits = []
                    for sym in syms:
                        bits.extend(symbol_bits(sym, bit_order))
                    for bitoff in range(16):
                        blob = bits_to_bytes(bits[bitoff:])
                        label = f"{oname}:perm={perm}:reverse={reverse}:bit_order={bit_order}:bitoff={bitoff}:bytes"
                        rec = (score(blob), label, printable(blob), blob[:256].hex())
                        records.append(rec)
                        if re.search(rb"(?i)NHNC\{", blob) or b"NHNC" in blob or b"flag" in blob.lower():
                            hits.append(rec)
                for alphabet_name, alphabet in alphabets.items():
                    for symoff in range(3):
                        blob = decode_base4_text(syms[symoff:], alphabet)
                        label = f"{oname}:perm={perm}:reverse={reverse}:symoff={symoff}:alphabet={alphabet_name}"
                        rec = (score(blob), label, printable(blob), blob[:256].hex())
                        records.append(rec)
                        if re.search(rb"(?i)NHNC\{", blob) or b"NHNC" in blob or b"flag" in blob.lower():
                            hits.append(rec)
    records.sort(reverse=True)
    lines = [f"rows={len(rows)}", f"tested_records={len(records)}", f"hits={len(hits)}", "", "HITS:"]
    for rec in hits[:100]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}, ensure_ascii=False))
    lines.append("")
    lines.append("TOP:")
    for rec in records[:120]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}, ensure_ascii=False))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"tested_records={len(records)} hits={len(hits)}")
    for rec in hits[:20]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}, ensure_ascii=False))
    print("TOP")
    for rec in records[:30]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}, ensure_ascii=False))


if __name__ == "__main__":
    raise SystemExit(main())
