#!/usr/bin/env python3
import ast
import re
from pathlib import Path

import explore_stage1_features as base


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"


def is_qr(a, p):
    return pow(a % p, (p - 1) // 2, p) == 1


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


def scan_blob(label, blob):
    if b"NHNC" in blob or b"flag" in blob.lower():
        print("HIT", label, printable(blob))
    for m in re.finditer(rb"NHNC\{[^}]{0,220}\}", blob):
        print("FLAG", m.group(0).decode())


def main():
    rows = []
    for c, n in ast.literal_eval(DATA.read_text()):
        fs = []
        base.factor(n, fs)
        fs.sort()
        rows.append((c, fs[0], fs[1]))

    # Bit encodings: c-k0 is square for 0, c-k1 is square for 1.
    for k0 in range(8):
        for k1 in range(8):
            if k0 == k1:
                continue
            bits = []
            amb = miss = 0
            for c, p, q in rows:
                z = is_qr(c - k0, p) and is_qr(c - k0, q)
                o = is_qr(c - k1, p) and is_qr(c - k1, q)
                if z and not o:
                    bits.append(0)
                elif o and not z:
                    bits.append(1)
                elif z and o:
                    amb += 1
                    bits.append(0)
                else:
                    miss += 1
                    bits.append(0)
            if miss < 400:
                for inv in [False, True]:
                    b2 = [b ^ int(inv) for b in bits]
                    for off in range(8):
                        for msb in [True, False]:
                            blob = bits_to_bytes(b2[off:], msb)
                            label = f"k0={k0}:k1={k1}:miss={miss}:amb={amb}:inv={inv}:off={off}:msb={msb}"
                            scan_blob(label, blob)
                print("PAIR", k0, k1, "miss", miss, "amb", amb)

    # Byte encoding: for each row, collect printable bytes b where c-b is QR.
    printable_rows = []
    unique = []
    for c, p, q in rows:
        vals = [b for b in range(32, 127) if is_qr(c - b, p) and is_qr(c - b, q)]
        printable_rows.append(vals)
        unique.append(vals[0] if len(vals) == 1 else ord("."))
    blob = bytes(unique)
    print("byte_unique_count", sum(1 for vals in printable_rows if len(vals) == 1), "avg_candidates", sum(len(v) for v in printable_rows) / len(printable_rows))
    scan_blob("byte_unique", blob)
    print("byte_unique_preview", printable(blob[:300]))


if __name__ == "__main__":
    raise SystemExit(main())
