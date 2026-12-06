#!/usr/bin/env python3
"""
Decode after geometry-derived row traversals.

Prior visual inspection was negative; this program turns geometry into explicit
orders (PCA projection, Morton/Z-order, nearest-neighbor walks) and scans row
features under those orders.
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


def norm_points(rows, xname, yname):
    xs = [field(r, xname) for r in rows]
    ys = [field(r, yname) for r in rows]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    out = []
    for r, x, y in zip(rows, xs, ys):
        nx = 0 if maxx == minx else (x - minx) / (maxx - minx)
        ny = 0 if maxy == miny else (y - miny) / (maxy - miny)
        out.append((r["idx"], nx, ny))
    return out


def field(r, name):
    if name == "c":
        return r["c"]
    if name == "n":
        return r["n"]
    if name == "p":
        return r["p"]
    if name == "q":
        return r["q"]
    if name == "sum":
        return r["p"] + r["q"]
    if name == "diff":
        return abs(r["p"] - r["q"])
    if name == "cp":
        return r["c"] % r["p"]
    if name == "cq":
        return r["c"] % r["q"]
    if name == "lp":
        return r["lp_c"]
    if name == "lq":
        return r["lq_c"]
    raise KeyError(name)


def morton_key(x, y, bits=16):
    xi = max(0, min((1 << bits) - 1, int(x * ((1 << bits) - 1))))
    yi = max(0, min((1 << bits) - 1, int(y * ((1 << bits) - 1))))
    z = 0
    for i in range(bits):
        z |= ((xi >> i) & 1) << (2 * i)
        z |= ((yi >> i) & 1) << (2 * i + 1)
    return z


def nearest_order(points, start_mode):
    remaining = {idx: (x, y) for idx, x, y in points}
    if start_mode == "minx":
        cur = min(remaining, key=lambda i: (remaining[i][0], remaining[i][1], i))
    elif start_mode == "miny":
        cur = min(remaining, key=lambda i: (remaining[i][1], remaining[i][0], i))
    else:
        cur = min(remaining)
    order = []
    while remaining:
        order.append(cur)
        x, y = remaining.pop(cur)
        if not remaining:
            break
        cur = min(remaining, key=lambda i: ((remaining[i][0] - x) ** 2 + (remaining[i][1] - y) ** 2, i))
    return order


def scan(label, blob, hits, best):
    m = FLAG_RE.search(blob)
    if m:
        hits.append((label, m.group(0)))
    pos = blob.find(b"NHNC{")
    if pos >= 0:
        hits.append((label + ":loose", blob[pos:pos + 120]))
    prefix = b"NHNC{"
    dist = 40
    if len(blob) >= len(prefix):
        dist = sum(((blob[i] >> b) & 1) != ((prefix[i] >> b) & 1) for i in range(len(prefix)) for b in range(8))
    printable = sum(32 <= b < 127 for b in blob[:160])
    best.append((dist, -printable, label, blob[:100]))


def clean(blob):
    return "".join(chr(b) if 32 <= b < 127 else "." for b in blob)


def main():
    rows = json.loads(CACHE.read_text())
    by_idx = {r["idx"]: r for r in rows}
    coord_pairs = [("c", "n"), ("p", "q"), ("cp", "cq"), ("sum", "diff"), ("lp", "lq")]
    orders = {}
    for xname, yname in coord_pairs:
        pts = norm_points(rows, xname, yname)
        orders[f"{xname}_{yname}_x"] = [idx for idx, _, _ in sorted(pts, key=lambda t: (t[1], t[2], t[0]))]
        orders[f"{xname}_{yname}_y"] = [idx for idx, _, _ in sorted(pts, key=lambda t: (t[2], t[1], t[0]))]
        orders[f"{xname}_{yname}_sum"] = [idx for idx, x, y in sorted(pts, key=lambda t: (t[1] + t[2], t[0]))]
        orders[f"{xname}_{yname}_diff"] = [idx for idx, x, y in sorted(pts, key=lambda t: (t[1] - t[2], t[0]))]
        orders[f"{xname}_{yname}_morton"] = [idx for idx, x, y in sorted(pts, key=lambda t: (morton_key(t[1], t[2]), t[0]))]
        for start in ["idx", "minx", "miny"]:
            orders[f"{xname}_{yname}_nn_{start}"] = nearest_order(pts, start)

    features = {
        "c_low": lambda r: r["c"] & 0xff,
        "n_low": lambda r: r["n"] & 0xff,
        "p_low": lambda r: r["p"] & 0xff,
        "q_low": lambda r: r["q"] & 0xff,
        "cp_low": lambda r: (r["c"] % r["p"]) & 0xff,
        "cq_low": lambda r: (r["c"] % r["q"]) & 0xff,
        "logp_low": lambda r: r["lp_c"] & 0xff,
        "logq_low": lambda r: r["lq_c"] & 0xff,
        "c_gt_n2": lambda r: 1 if 2 * r["c"] > r["n"] else 0,
        "p_lt_q": lambda r: 1 if r["p"] < r["q"] else 0,
        "log_cmp": lambda r: 1 if r["lp_c"] < r["lq_c"] else 0,
    }
    hits = []
    best = []
    tested = 0
    for oname, order in orders.items():
        ordered = [by_idx[i] for i in order]
        for fname, fn in features.items():
            vals = [fn(r) for r in ordered]
            if max(vals) <= 1:
                streams = {
                    "bits_msb": pack_bits(vals, True),
                    "bits_lsb": pack_bits(vals, False),
                    "bits_msb_inv": pack_bits([x ^ 1 for x in vals], True),
                    "bits_lsb_inv": pack_bits([x ^ 1 for x in vals], False),
                }
            else:
                streams = {
                    "raw": bytes(vals),
                    "mod95": bytes(32 + (x % 95) for x in vals),
                    "xor67": bytes(x ^ 0x67 for x in vals),
                    "xor76": bytes(x ^ 0x76 for x in vals),
                }
            for enc, blob in streams.items():
                tested += 1
                scan(f"{oname}:{fname}:{enc}", blob, hits, best)
    print("GEOM10_ORDERS", len(orders))
    print("GEOM10_TESTED", tested)
    print("GEOM10_HITS", len(hits))
    for label, hit in hits[:80]:
        print("GEOM10_HIT", label, repr(hit[:160]))
    print("GEOM10_BEST")
    for dist, neg_print, label, blob in sorted(best)[:40]:
        print("GEOM10_BEST", dist, -neg_print, label, clean(blob))


if __name__ == "__main__":
    main()
