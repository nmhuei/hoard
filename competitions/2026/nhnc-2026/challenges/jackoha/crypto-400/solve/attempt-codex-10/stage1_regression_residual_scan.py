#!/usr/bin/env python3
"""
Scan real-valued correlation residual channels between c and n.

The pairs have a measured Pearson correlation around 0.395. Prior affine work
tested exact modular maps; this tests whether signs/ranks/quantiles of ordinary
least-squares residuals carry the 896-bit stage flag.
"""
import json
import math
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / "solve" / "attempt-codex-07" / "stage1_factor_log_cache.json"
FLAG_RE = re.compile(rb"NHNC\{[ -~]{4,180}\}")


def pack_bits(bits, msb=True):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for j, b in enumerate(bits[i:i + 8]):
            v |= (b & 1) << ((7 - j) if msb else j)
        out.append(v)
    return bytes(out)


def scan(label, blob, hits, previews):
    m = FLAG_RE.search(blob)
    if m:
        hits.append((label, m.group(0)))
    pos = blob.find(b"NHNC{")
    if pos >= 0:
        hits.append((label + ":loose", blob[pos:pos + 120]))
    printable = sum(32 <= b < 127 for b in blob[:160])
    if printable >= 100 or blob.startswith(b"NH"):
        previews.append((label, printable, blob[:120]))


def clean(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    var = sum((x - mx) ** 2 for x in xs)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    a = cov / var
    b = my - a * mx
    return a, b


def rank_values(vals):
    order = sorted(range(len(vals)), key=lambda i: (vals[i], i))
    ranks = [0] * len(vals)
    for rank, idx in enumerate(order):
        ranks[idx] = rank
    return ranks


def main():
    rows = json.loads(CACHE.read_text())
    base_orders = {
        "file": rows,
        "reverse": list(reversed(rows)),
        "by_c": sorted(rows, key=lambda r: r["c"]),
        "by_n": sorted(rows, key=lambda r: r["n"]),
        "by_p": sorted(rows, key=lambda r: r["p"]),
        "by_q": sorted(rows, key=lambda r: r["q"]),
    }
    models = {
        "c_from_n": ([float(r["n"]) for r in rows], [float(r["c"]) for r in rows]),
        "n_from_c": ([float(r["c"]) for r in rows], [float(r["n"]) for r in rows]),
        "c_from_pqsum": ([float(r["p"] + r["q"]) for r in rows], [float(r["c"]) for r in rows]),
        "c_from_pqdiff": ([float(abs(r["p"] - r["q"])) for r in rows], [float(r["c"]) for r in rows]),
        "n_from_pqsum": ([float(r["p"] + r["q"]) for r in rows], [float(r["n"]) for r in rows]),
    }
    hits = []
    previews = []
    tested = 0
    for model_name, (xs, ys) in models.items():
        a, b = ols(xs, ys)
        residuals_by_idx = [ys[i] - (a * xs[i] + b) for i in range(len(rows))]
        absres_by_idx = [abs(x) for x in residuals_by_idx]
        ranks = rank_values(residuals_by_idx)
        absranks = rank_values(absres_by_idx)
        median = sorted(residuals_by_idx)[len(rows) // 2]
        q1 = sorted(residuals_by_idx)[len(rows) // 4]
        q3 = sorted(residuals_by_idx)[3 * len(rows) // 4]
        idx_to_pos = {r["idx"]: pos for pos, r in enumerate(rows)}
        print("REG10_MODEL", model_name, "a", "%.12g" % a, "b", "%.12g" % b, "median", "%.3f" % median)
        for order_name, ordered in base_orders.items():
            idxs = [r["idx"] for r in ordered]
            res = [residuals_by_idx[idx_to_pos[i]] for i in idxs]
            ar = [absres_by_idx[idx_to_pos[i]] for i in idxs]
            rr = [ranks[idx_to_pos[i]] for i in idxs]
            arr = [absranks[idx_to_pos[i]] for i in idxs]
            bitsets = {
                "sign": [1 if x > 0 else 0 for x in res],
                "above_median": [1 if x > median else 0 for x in res],
                "outside_iqr": [1 if x < q1 or x > q3 else 0 for x in res],
                "abs_above_median": [1 if x > sorted(absres_by_idx)[len(rows)//2] else 0 for x in ar],
                "rank_parity": [x & 1 for x in rr],
                "absrank_parity": [x & 1 for x in arr],
                "rank_bit1": [(x >> 1) & 1 for x in rr],
                "rank_bit2": [(x >> 2) & 1 for x in rr],
            }
            bytestreams = {
                "rank_low": bytes(x & 0xff for x in rr),
                "absrank_low": bytes(x & 0xff for x in arr),
                "rank_mod95": bytes(32 + (x % 95) for x in rr),
                "absrank_mod95": bytes(32 + (x % 95) for x in arr),
                "res_bucket16": bytes(min(255, int(abs(x) / (1 << 58))) for x in res),
            }
            for name, bits in bitsets.items():
                for inv in [False, True]:
                    bs = [b ^ int(inv) for b in bits]
                    for endian in [True, False]:
                        tested += 1
                        scan(f"{model_name}:{order_name}:{name}:inv{int(inv)}:{'msb' if endian else 'lsb'}", pack_bits(bs, endian), hits, previews)
            for name, blob in bytestreams.items():
                tested += 1
                scan(f"{model_name}:{order_name}:{name}", blob, hits, previews)
    print("REG10_TESTED", tested)
    print("REG10_HITS", len(hits))
    for label, hit in hits[:80]:
        print("REG10_HIT", label, repr(hit[:160]))
    print("REG10_PREVIEWS", len(previews))
    for label, printable, blob in sorted(previews, key=lambda x: (-x[1], x[0]))[:40]:
        print("REG10_PREVIEW", printable, label, clean(blob))


if __name__ == "__main__":
    main()
