#!/usr/bin/env python3
"""Solve A.x = b over GF(2) from extracted columns, decode x -> flag.

A col i (lever z=67+i) = set S_i of toggled bulb-z. Row r (bulb z=67+r): bit i set
iff (67+r) in S_i. Lights Out: final = baseline XOR A.x = 0  => A.x = baseline.
x (256 bits) = levers to press = flag bytes. If A is rank-deficient, enumerate the
solution coset (particular + nullspace span) for a printable grey{...}.
"""
import json, os, sys

ZS = list(range(67, 323))
N = 256
MASK = (1 << N) - 1

def load_columns(path="A_columns.jsonl"):
    cols = {}
    for line in open(path):
        line = line.strip()
        if line:
            d = json.loads(line); cols[d["i"]] = set(d["S"])
    return cols

def load_baseline(path="baseline.txt"):
    bits = open(path).read().split("\n")[1].strip()
    assert len(bits) == 256
    return [int(c) for c in bits]

def build_rows(cols):
    rows = [0]*N
    for i in range(N):
        for z in cols[i]:
            rows[z-67] |= (1 << i)
    return rows

def reduce_system(rows, b):
    """Gauss-Jordan on augmented [rows | b]. Returns (mat, pivots, pivcol_of)."""
    mat = [rows[r] | (b[r] << N) for r in range(N)]
    pivcol_of = [-1]*N          # pivcol_of[col] = reduced-row index, or -1
    row = 0
    pivots = []
    for col in range(N):
        sel = -1
        for rr in range(row, N):
            if (mat[rr] >> col) & 1:
                sel = rr; break
        if sel == -1:
            continue
        mat[row], mat[sel] = mat[sel], mat[row]
        for rr in range(N):
            if rr != row and ((mat[rr] >> col) & 1):
                mat[rr] ^= mat[row]
        pivcol_of[col] = row
        pivots.append(col)
        row += 1
        if row == N:
            break
    return mat, pivots, pivcol_of, row

def particular_and_nullspace(rows, b):
    mat, pivots, pivcol_of, rank = reduce_system(rows, b)
    # consistency
    for rr in range(N):
        if (mat[rr] & MASK) == 0 and ((mat[rr] >> N) & 1):
            return None, None, rank
    free_cols = [c for c in range(N) if pivcol_of[c] == -1]
    # particular solution: free vars = 0, pivot var = b-bit of its row
    x = 0
    for col in pivots:
        if (mat[pivcol_of[col]] >> N) & 1:
            x |= (1 << col)
    # nullspace basis: one vector per free col
    basis = []
    for fc in free_cols:
        v = (1 << fc)
        for col in pivots:
            prow = pivcol_of[col]
            if (mat[prow] >> fc) & 1:
                v |= (1 << col)
        basis.append(v)
    return x, basis, rank

def verify(rows, b, x):
    return all(bin(rows[r] & x).count("1") % 2 == b[r] for r in range(N))

def bits_list(x):
    return [(x >> i) & 1 for i in range(N)]

def transpose16(seq):
    out = [0]*256
    for rr in range(16):
        for cc in range(16):
            out[cc*16+rr] = seq[rr*16+cc]
    return out

def decode_variants(x):
    bl = bits_list(x)
    orders = {"zasc": bl, "zdesc": bl[::-1],
              "zasc_T": transpose16(bl), "zdesc_T": transpose16(bl[::-1])}
    for oname, seq in orders.items():
        for bo in ("msb", "lsb"):
            bs = bytearray()
            for k in range(32):
                byte = 0
                for j in range(8):
                    bit = seq[8*k+j]
                    byte |= bit << ((7-j) if bo == "msb" else j)
                bs.append(byte)
            yield f"{oname}/{bo}", bytes(bs)

def printable(bs):
    return all(32 <= c < 127 for c in bs)

def scan_x(x, source):
    out = []
    for label, bs in decode_variants(x):
        if printable(bs):
            grey = bs.startswith(b"grey{")
            out.append((source, label, bs, grey))
    return out

def main():
    cols = load_columns()
    print(f"columns loaded: {len(cols)}/256")
    if len(cols) < N:
        print("INCOMPLETE — run after extraction finishes");
    base = load_baseline()
    rows = build_rows(cols)
    found = []
    for tname, b in (("baseline", base),
                     ("complement", [1-v for v in base]),
                     ("zero", [0]*N)):
        res = particular_and_nullspace(rows, b)
        x, basis, rank = res
        if x is None:
            print(f"target={tname}: rank={rank} INCONSISTENT"); continue
        print(f"target={tname}: rank={rank} nullity={len(basis)} verify={verify(rows,b,x)} pop={bin(x).count('1')}")
        # particular
        for hit in scan_x(x, f"{tname}/particular"):
            print("   ", hit[0], hit[1], hit[2], "<<<GREY" if hit[3] else "")
            if hit[3]: found.append((hit[2], x))
        # coset search
        if basis:
            k = len(basis)
            print(f"    coset: {k} nullspace vectors")
            if k <= 24:
                for combo in range(1, 1 << k):
                    xx = x
                    c = combo
                    bi = 0
                    while c:
                        if c & 1: xx ^= basis[bi]
                        c >>= 1; bi += 1
                    for hit in scan_x(xx, f"{tname}/coset{combo}"):
                        if hit[3]:
                            print("    GREY in coset:", hit[2])
                            found.append((hit[2], xx))
            else:
                print("    nullity too large for brute coset; need targeted search")
    print()
    if found:
        bs, x = found[0]
        open("FLAG.txt", "w").write(bs.decode()+"\n")
        # persist the press vector for oracle self-verify
        json.dump({"x_bits": bits_list(x)}, open("flag_x.json","w"))
        print("WROTE FLAG.txt:", bs)
    else:
        print("no grey{ yet")

if __name__ == "__main__":
    main()
