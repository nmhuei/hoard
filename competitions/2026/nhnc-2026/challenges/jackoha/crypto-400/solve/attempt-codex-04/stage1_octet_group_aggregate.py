#!/usr/bin/env python3
import ast
import json
import re
from functools import reduce
from operator import xor
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_octet_group_aggregate_report.txt"
OUTDIR = HERE / "octet_group_hits"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "cp": c % p, "cq": c % q, "diff": q - p, "sum": p + q,
            "n_c": n - c, "cdivp": c // p, "cdivq": c // q,
        })
    return rows


def perm_rank(vals):
    # Lehmer rank modulo 256 for the relative order inside a group.
    order = sorted(range(len(vals)), key=lambda i: (vals[i], i))
    rank = 0
    fact = 1
    seen = []
    for x in reversed(order):
        less = sum(1 for y in seen if y < x)
        rank = (rank + less * fact) & 0xff
        seen.append(x)
        fact = (fact * len(seen)) & 0xff
    return rank


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    return sum(32 <= b <= 126 for b in blob) / len(blob) + 0.3 * sum(b in useful for b in blob) / len(blob)


def emit(records, hits, label, blob):
    rec = (score(blob), label, printable(blob), blob[:160].hex())
    records.append(rec)
    if re.search(rb"(?i)NHNC\{", blob) or b"flag" in blob.lower():
        OUTDIR.mkdir(exist_ok=True)
        (OUTDIR / f"hit_{len(hits):03d}.bin").write_bytes(blob)
        hits.append(rec)


def main():
    rows = load_rows()
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_cp": sorted(rows, key=lambda r: r["cp"]),
        "sort_cq": sorted(rows, key=lambda r: r["cq"]),
        "sort_ratio_cn": sorted(rows, key=lambda r: r["c"] / r["n"]),
    }
    fields = ["c", "n", "p", "q", "cp", "cq", "diff", "sum", "n_c", "cdivp", "cdivq"]
    records, hits = [], []
    for oname, ordered in orders.items():
        for group_size in (8, 7):
            groups = [ordered[i:i+group_size] for i in range(0, len(ordered) - group_size + 1, group_size)]
            for field in fields:
                chunks = [[r[field] for r in g] for g in groups]
                low_chunks = [[v & 0xff for v in vals] for vals in chunks]
                emit(records, hits, f"{oname}:g{group_size}:{field}:sum_low8", bytes(sum(vals) & 0xff for vals in low_chunks))
                emit(records, hits, f"{oname}:g{group_size}:{field}:xor_low8", bytes(reduce(xor, vals, 0) & 0xff for vals in low_chunks))
                emit(records, hits, f"{oname}:g{group_size}:{field}:min_low8", bytes(min(vals) & 0xff for vals in low_chunks))
                emit(records, hits, f"{oname}:g{group_size}:{field}:max_low8", bytes(max(vals) & 0xff for vals in low_chunks))
                emit(records, hits, f"{oname}:g{group_size}:{field}:median_low8", bytes(sorted(vals)[len(vals)//2] & 0xff for vals in low_chunks))
                emit(records, hits, f"{oname}:g{group_size}:{field}:perm_rank", bytes(perm_rank(vals) for vals in chunks))
                # Adjacent comparison mask inside the group.
                masks = []
                for vals in chunks:
                    m = 0
                    for j in range(len(vals) - 1):
                        m |= (1 if vals[j] < vals[j+1] else 0) << j
                    masks.append(m & 0xff)
                emit(records, hits, f"{oname}:g{group_size}:{field}:adj_lt_mask", bytes(masks))
                # Count thresholded values relative to the row-local median in the group.
                counts = []
                for vals in chunks:
                    med = sorted(vals)[len(vals)//2]
                    counts.append(sum(1 for v in vals if v < med))
                emit(records, hits, f"{oname}:g{group_size}:{field}:count_lt_group_median", bytes(counts))
                # Use high bytes too; primes and c are generated at fixed widths.
                for byte in range(1, 8):
                    byte_chunks = [[(v >> (8 * byte)) & 0xff for v in vals] for vals in chunks]
                    emit(records, hits, f"{oname}:g{group_size}:{field}:byte{byte}_xor", bytes(reduce(xor, vals, 0) & 0xff for vals in byte_chunks))
                    emit(records, hits, f"{oname}:g{group_size}:{field}:byte{byte}_sum", bytes(sum(vals) & 0xff for vals in byte_chunks))
    records.sort(reverse=True)
    lines = [f"rows={len(rows)}", f"tested={len(records)}", f"hits={len(hits)}", "", "HITS:"]
    for rec in hits[:100]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    lines += ["", "TOP:"]
    for rec in records[:150]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"tested={len(records)} hits={len(hits)}")
    for rec in hits[:30]:
        print(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2]}))


if __name__ == "__main__":
    raise SystemExit(main())
