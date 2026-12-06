#!/usr/bin/env python3
import ast
import json
import math
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_cross_gcd_relation_probe_report.txt"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        rows.append({"i": i, "c": c, "n": n, "p": p, "q": q, "sum": p + q, "diff": q - p})
    return rows


def main():
    rows = load_rows()
    factor_owner = {}
    for r in rows:
        factor_owner[r["p"]] = (r["i"], "p")
        factor_owner[r["q"]] = (r["i"], "q")

    direct_hits = []
    shifts = set(list(range(-256, 257)) + [-65537, 65537])
    transforms = {
        "c": lambda r: r["c"],
        "n_minus_c": lambda r: r["n"] - r["c"],
        "c_plus_sum": lambda r: r["c"] + r["sum"],
        "c_minus_sum": lambda r: r["c"] - r["sum"],
        "c_plus_diff": lambda r: r["c"] + r["diff"],
        "c_minus_diff": lambda r: r["c"] - r["diff"],
    }
    for r in rows:
        for tname, fn in transforms.items():
            base = fn(r)
            for fac, owner in factor_owner.items():
                if owner[0] == r["i"]:
                    continue
                rem = (-base) % fac
                candidates = [rem]
                if rem:
                    candidates.append(rem - fac)
                for k in candidates:
                    if k in shifts:
                        x = base + k
                        if x:
                            direct_hits.append({"row": r["i"], "transform": tname, "shift": k, "factor": fac, "owner": owner, "cofactor_bits": abs(x // fac).bit_length()})
                        break

    pair_hits = []
    pair_transforms = [
        ("c_i_minus_c_j", lambda a, b: a["c"] - b["c"]),
        ("c_i_plus_c_j", lambda a, b: a["c"] + b["c"]),
        ("c_i_minus_n_j_c_j", lambda a, b: a["c"] - (b["n"] - b["c"])),
        ("n_i_c_i_minus_c_j", lambda a, b: (a["n"] - a["c"]) - b["c"]),
    ]
    for i, a in enumerate(rows):
        for j, b in enumerate(rows):
            if i == j:
                continue
            for name, fn in pair_transforms:
                x = abs(fn(a, b))
                if x == 0:
                    continue
                g = math.gcd(x, a["n"])
                if 1 < g < a["n"]:
                    pair_hits.append({"row": i, "other": j, "transform": name, "g": g, "which": "p" if g == a["p"] else "q" if g == a["q"] else "other"})
                    break

    by_transform = Counter(h["transform"] for h in direct_hits)
    by_shift = Counter(h["shift"] for h in direct_hits)
    by_pair_transform = Counter(h["transform"] for h in pair_hits)
    lines = [
        f"rows={len(rows)}",
        f"direct_factor_hits={len(direct_hits)}",
        f"pair_gcd_hits={len(pair_hits)}",
        "direct_by_transform=" + repr(by_transform.most_common()),
        "direct_by_shift=" + repr(by_shift.most_common(30)),
        "pair_by_transform=" + repr(by_pair_transform.most_common()),
        "",
        "DIRECT_HITS:",
    ]
    for h in direct_hits[:300]:
        lines.append(json.dumps(h, sort_keys=True))
    lines.append("")
    lines.append("PAIR_HITS:")
    for h in pair_hits[:300]:
        lines.append(json.dumps(h, sort_keys=True))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print("\n".join(lines[:8]))


if __name__ == "__main__":
    raise SystemExit(main())
