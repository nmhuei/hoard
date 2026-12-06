#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_expr_order_synth_report.txt"
OUTDIR = HERE / "expr_order_hits"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        rows.append({
            "i": i, "c": c, "n": n, "p": p, "q": q,
            "sum": p + q, "diff": q - p, "xor": p ^ q,
            "cp": c % p, "cq": c % q, "cdivp": c // p, "cdivq": c // q,
            "n_c": n - c, "phi": (p - 1) * (q - 1),
        })
    return rows


def printable(blob, limit=160):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    if not blob:
        return 0.0
    return sum(32 <= b <= 126 for b in blob) / len(blob) + 0.25 * sum(b in useful for b in blob) / len(blob)


def make_exprs():
    fields = ["c", "n", "p", "q", "sum", "diff", "xor", "cp", "cq", "cdivp", "cdivq", "n_c"]
    exprs = []
    for f in fields:
        exprs.append((f"{f}:low8", lambda r, f=f: r[f] & 0xff))
        for sh in range(0, 64, 8):
            exprs.append((f"{f}:byte{sh//8}", lambda r, f=f, sh=sh: (r[f] >> sh) & 0xff))
    binary_fields = ["c", "n", "p", "q", "sum", "diff", "xor", "cp", "cq", "cdivp", "cdivq", "n_c"]
    for a in binary_fields:
        for b in binary_fields:
            if a >= b:
                continue
            exprs.append((f"{a}_xor_{b}:low8", lambda r, a=a, b=b: (r[a] ^ r[b]) & 0xff))
            exprs.append((f"{a}_add_{b}:low8", lambda r, a=a, b=b: (r[a] + r[b]) & 0xff))
            exprs.append((f"{a}_sub_{b}:low8", lambda r, a=a, b=b: (r[a] - r[b]) & 0xff))
            exprs.append((f"{b}_sub_{a}:low8", lambda r, a=a, b=b: (r[b] - r[a]) & 0xff))
    return exprs


def make_orders(rows):
    key_fields = ["i", "c", "n", "p", "q", "sum", "diff", "xor", "cp", "cq", "cdivp", "cdivq", "n_c", "phi"]
    orders = {"file": rows, "revfile": list(reversed(rows))}
    for f in key_fields:
        orders[f"sort_{f}"] = sorted(rows, key=lambda r, f=f: r[f])
        orders[f"rsort_{f}"] = sorted(rows, key=lambda r, f=f: r[f], reverse=True)
    orders["sort_ratio_cn"] = sorted(rows, key=lambda r: r["c"] / r["n"])
    orders["rsort_ratio_cn"] = sorted(rows, key=lambda r: r["c"] / r["n"], reverse=True)
    orders["sort_ratio_cp"] = sorted(rows, key=lambda r: r["cp"] / r["p"])
    orders["sort_ratio_cq"] = sorted(rows, key=lambda r: r["cq"] / r["q"])
    return orders


def main():
    rows = load_rows()
    exprs = make_exprs()
    orders = make_orders(rows)
    OUTDIR.mkdir(exist_ok=True)
    records = []
    hits = []
    tested = 0
    for oname, ordered in orders.items():
        for ename, fn in exprs:
            blob = bytes(fn(r) for r in ordered)
            tested += 1
            hit = re.search(rb"(?i)NHNC\{", blob) or b"flag" in blob.lower()
            rec = (score(blob), oname, ename, printable(blob), blob[:160].hex())
            if hit:
                (OUTDIR / f"hit_{len(hits):03d}.bin").write_bytes(blob)
                hits.append(rec)
            records.append(rec)
            # Try bytewise differences too; this catches order-dependent delta encodings.
            delta = bytes((blob[i] - blob[i - 1]) & 0xff for i in range(1, len(blob)))
            tested += 1
            hit = re.search(rb"(?i)NHNC\{", delta) or b"flag" in delta.lower()
            rec = (score(delta), oname, ename + ":delta", printable(delta), delta[:160].hex())
            if hit:
                (OUTDIR / f"hit_{len(hits):03d}.bin").write_bytes(delta)
                hits.append(rec)
            records.append(rec)
    records.sort(reverse=True)
    lines = [f"rows={len(rows)}", f"expressions={len(exprs)}", f"orders={len(orders)}", f"tested={tested}", f"hits={len(hits)}", "", "HITS:"]
    for rec in hits[:100]:
        lines.append(json.dumps({"score": rec[0], "order": rec[1], "expr": rec[2], "preview": rec[3], "hex": rec[4]}))
    lines += ["", "TOP:"]
    for rec in records[:150]:
        lines.append(json.dumps({"score": rec[0], "order": rec[1], "expr": rec[2], "preview": rec[3], "hex": rec[4]}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(f"expressions={len(exprs)} orders={len(orders)} tested={tested} hits={len(hits)}")
    for rec in hits[:20]:
        print(json.dumps({"score": rec[0], "order": rec[1], "expr": rec[2], "preview": rec[3]}))


if __name__ == "__main__":
    raise SystemExit(main())
