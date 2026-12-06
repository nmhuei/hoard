#!/usr/bin/env python3
import ast
import json
import math
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_grid_transpose_search_report.txt"
OUTDIR = HERE / "grid_transpose_hits"


def legendre(a, p):
    v = pow(a % p, (p - 1) // 2, p)
    return 1 if v == 1 else -1 if v == p - 1 else 0


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        lp = 0 if legendre(c, p) == 1 else 1
        lq = 0 if legendre(c, q) == 1 else 1
        row = {
            "i": i,
            "c": c,
            "n": n,
            "p": p,
            "q": q,
            "sum": p + q,
            "diff": q - p,
            "xor": p ^ q,
            "cp": c % p,
            "cq": c % q,
            "cdivp": c // p,
            "cdivq": c // q,
            "phi": (p - 1) * (q - 1),
            "lam": math.lcm(p - 1, q - 1),
            "lp": lp,
            "lq": lq,
            "jac": lp ^ lq,
        }
        rows.append(row)
    return rows


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    usable = len(bits) - len(bits) % 8
    for i in range(0, usable, 8):
        group = bits[i:i + 8]
        v = 0
        if msb:
            for bit in group:
                v = (v << 1) | bit
        else:
            for j, bit in enumerate(group):
                v |= bit << j
        out.append(v)
    return bytes(out)


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def text_score(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    printable_count = sum(32 <= b <= 126 or b in (9, 10, 13) for b in blob)
    useful_count = sum(b in useful for b in blob)
    brace_count = sum(b in b"{}_" for b in blob)
    return printable_count / len(blob) + 0.25 * useful_count / len(blob) + 0.08 * brace_count / len(blob)


def prefix_distance(blob):
    targets = [b"NHNC{", b"nhnc{"]
    if len(blob) < 5:
        return 40
    return min(sum((blob[i] if i < len(blob) else -1) != t[i] for i in range(len(t))) for t in targets)


def grid_reads(bits, h, w):
    grid = [bits[r * w:(r + 1) * w] for r in range(h)]
    variants = {}
    variants["row"] = [b for row in grid for b in row]
    variants["row_rev"] = [b for row in reversed(grid) for b in row]
    variants["row_flip"] = [b for row in grid for b in reversed(row)]
    variants["row_rev_flip"] = [b for row in reversed(grid) for b in reversed(row)]
    variants["serp_row"] = [b for r, row in enumerate(grid) for b in (row if r % 2 == 0 else list(reversed(row)))]
    variants["serp_row_rev"] = [b for r, row in enumerate(reversed(grid)) for b in (row if r % 2 == 0 else list(reversed(row)))]
    variants["col"] = [grid[r][c] for c in range(w) for r in range(h)]
    variants["col_rev"] = [grid[r][c] for c in reversed(range(w)) for r in range(h)]
    variants["col_flip"] = [grid[r][c] for c in range(w) for r in reversed(range(h))]
    variants["serp_col"] = [grid[r][c] for c in range(w) for r in (range(h) if c % 2 == 0 else reversed(range(h)))]
    return variants


def make_channels(rows):
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_sum": sorted(rows, key=lambda r: r["sum"]),
        "sort_diff": sorted(rows, key=lambda r: r["diff"]),
        "sort_cp": sorted(rows, key=lambda r: r["cp"]),
        "sort_cq": sorted(rows, key=lambda r: r["cq"]),
    }
    numeric = ["c", "n", "p", "q", "diff", "xor", "cp", "cq"]
    for oname, ordered in orders.items():
        for name in ["lp", "lq", "jac"]:
            yield f"{oname}:{name}", [r[name] for r in ordered]
        for field in numeric:
            vals = [r[field] for r in ordered]
            maxbit = max(v.bit_length() for v in vals)
            bit_positions = sorted(set(list(range(16)) + [maxbit - j for j in range(1, min(9, maxbit + 1))]))
            for k in bit_positions:
                if k < 0:
                    continue
                yield f"{oname}:{field}:bit{k}", [(v >> k) & 1 for v in vals]
            for mod in (3, 5, 7, 11, 257):
                yield f"{oname}:{field}:res_lt_half_mod{mod}", [1 if (v % mod) < (mod // 2) else 0 for v in vals]
            med = sorted(vals)[len(vals) // 2]
            yield f"{oname}:{field}:gt_median", [1 if v > med else 0 for v in vals]
            yield f"{oname}:{field}:delta_gt0", [0] + [1 if vals[i] > vals[i - 1] else 0 for i in range(1, len(vals))]
        for a, b in [("c", "n"), ("c", "p"), ("c", "q"), ("cp", "cq"), ("p", "q"), ("sum", "diff")]:
            yield f"{oname}:{a}_low8_gt_{b}_low8", [1 if (r[a] & 0xff) > (r[b] & 0xff) else 0 for r in ordered]
            yield f"{oname}:{a}_xor_{b}:bit0", [((r[a] ^ r[b]) & 1) for r in ordered]


def main():
    rows = load_rows()
    dims = [(7, 128), (128, 7), (8, 112), (112, 8)]
    OUTDIR.mkdir(exist_ok=True)
    records = []
    hits = []
    tested = 0
    for chan_label, base_bits in make_channels(rows):
        if len(base_bits) != 896:
            continue
        for invert in (False, True):
            bits0 = [b ^ int(invert) for b in base_bits]
            for h, w in dims:
                for read_name, bits1 in grid_reads(bits0, h, w).items():
                    for offset in range(8):
                        sliced = bits1[offset:]
                        for msb in (True, False):
                            blob = bits_to_bytes(sliced, msb=msb)
                            label = f"{chan_label}:inv={invert}:dim={h}x{w}:read={read_name}:off={offset}:msb={msb}"
                            pd = prefix_distance(blob)
                            sc = text_score(blob)
                            rec = (pd, -sc, label, blob[:180], blob[:160])
                            records.append(rec)
                            if len(records) > 1000:
                                records.sort()
                                del records[400:]
                            tested += 1
                            if tested % 1000000 == 0:
                                print(f"progress tested={tested} hits={len(hits)}", file=sys.stderr, flush=True)
                            if re.search(rb"(?i)NHNC\{", blob) or b"flag" in blob.lower():
                                hits.append(rec)
                                safe = f"hit_{len(hits):03d}.bin"
                                (OUTDIR / safe).write_bytes(blob)
    records.sort()
    lines = [f"rows={len(rows)}", f"tested={tested}", f"hits={len(hits)}", "", "HITS:"]
    for rec in hits[:100]:
        lines.append(json.dumps({"prefix_dist": rec[0], "score": -rec[1], "label": rec[2], "preview": printable(rec[3]), "hex": rec[4].hex()}))
    lines.append("")
    lines.append("TOP_PREFIX_OR_TEXT:")
    for rec in records[:160]:
        lines.append(json.dumps({"prefix_dist": rec[0], "score": -rec[1], "label": rec[2], "preview": printable(rec[3]), "hex": rec[4].hex()}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"tested={tested} hits={len(hits)}")
    print("TOP")
    for rec in records[:40]:
        print(json.dumps({"prefix_dist": rec[0], "score": -rec[1], "label": rec[2], "preview": printable(rec[3])}))


if __name__ == "__main__":
    raise SystemExit(main())
