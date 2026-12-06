#!/usr/bin/env python3
import ast
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
STATE_INDEX = {
    (1, 1): 0,
    (1, -1): 1,
    (-1, 1): 2,
    (-1, -1): 3,
}


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - len(bits) % 8, 8):
        group = bits[i:i + 8]
        b = 0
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
    good = sum((32 <= b < 127) or b in (9, 10, 13) for b in blob)
    allowed = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_:-=+/ ")
    useful = sum(b in allowed for b in blob)
    flaggy = sum(b in b"NHNC{}_" for b in blob)
    return good / len(blob) + 0.3 * useful / len(blob) + 0.2 * flaggy / len(blob)


def load_rows():
    rows = []
    for i, (c, n) in enumerate(ast.literal_eval(DATA.read_text())):
        fs = []
        base.factor(n, fs)
        fs.sort()
        p, q = fs
        rows.append({
            "i": i,
            "c": c,
            "n": n,
            "p": p,
            "q": q,
            "sum": p + q,
            "diff": q - p,
            "state": (base.legendre(c, p), base.legendre(c, q)),
        })
    return rows


def main():
    rows = load_rows()
    orders = {
        "orig": rows,
        "rev": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_sum": sorted(rows, key=lambda r: r["sum"]),
        "sort_diff": sorted(rows, key=lambda r: r["diff"]),
    }
    ranked = []
    for order_name, ordered in orders.items():
        states = [STATE_INDEX[r["state"]] for r in ordered]
        for mapping in range(16):
            raw_bits = [(mapping >> st) & 1 for st in states]
            for invert in [False, True]:
                bits = [b ^ int(invert) for b in raw_bits]
                for reverse_bits in [False, True]:
                    seq = list(reversed(bits)) if reverse_bits else bits
                    for off in range(8):
                        for msb in [True, False]:
                            blob = bits_to_bytes(seq[off:], msb)
                            label = f"{order_name}:map={mapping:04b}:invert={invert}:revbits={reverse_bits}:off={off}:msb={msb}"
                            if b"NHNC" in blob or b"flag" in blob.lower():
                                print("HIT", label, printable(blob))
                            ranked.append((score(blob), label, printable(blob[:160])))

    print("TOP")
    for sc, label, preview in sorted(ranked, reverse=True)[:100]:
        print(f"{sc:.4f} {label} {preview}")


if __name__ == "__main__":
    raise SystemExit(main())
