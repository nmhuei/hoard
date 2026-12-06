#!/usr/bin/env python3
import ast
import json
import math
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_feature_xor_composer_report.txt"
OUTDIR = HERE / "xor_composer_candidates"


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
        rows.append({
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
            "lp": lp,
            "lq": lq,
            "jac": lp ^ lq,
        })
    return rows


def prefix_value(bits, width):
    v = 0
    for b in bits[:width]:
        v = (v << 1) | b
    return v


def bits_to_int(bits):
    v = 0
    for i, b in enumerate(bits):
        if b:
            v |= 1 << i
    return v


def target_bits(text, lsb=False):
    out = []
    for ch in text.encode():
        rng = range(8) if lsb else range(7, -1, -1)
        out.extend((ch >> k) & 1 for k in rng)
    return out


def int_to_blob(v, length, lsb=False):
    usable = length - length % 8
    out = bytearray()
    for i in range(0, usable, 8):
        b = 0
        if lsb:
            for j in range(8):
                b |= ((v >> (i + j)) & 1) << j
        else:
            for j in range(8):
                b = (b << 1) | ((v >> (i + j)) & 1)
        out.append(b)
    return bytes(out)


def printable(blob, limit=160):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score_blob(blob):
    if not blob:
        return 0.0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    printable_count = sum(32 <= b <= 126 or b in (9, 10, 13) for b in blob)
    useful_count = sum(b in useful for b in blob)
    return printable_count / len(blob) + 0.35 * useful_count / len(blob)


def make_base_channels(rows):
    orders = {
        "file": rows,
        "revfile": list(reversed(rows)),
        "sort_c": sorted(rows, key=lambda r: r["c"]),
        "sort_n": sorted(rows, key=lambda r: r["n"]),
        "sort_p": sorted(rows, key=lambda r: r["p"]),
        "sort_q": sorted(rows, key=lambda r: r["q"]),
        "sort_cp": sorted(rows, key=lambda r: r["cp"]),
        "sort_cq": sorted(rows, key=lambda r: r["cq"]),
        "sort_diff": sorted(rows, key=lambda r: r["diff"]),
    }
    fields = ["c", "n", "p", "q", "sum", "diff", "xor", "cp", "cq", "cdivp", "cdivq"]
    for oname, ordered in orders.items():
        for name in ("lp", "lq", "jac"):
            yield f"{oname}:{name}", [r[name] for r in ordered]
        for field in fields:
            vals = [r[field] for r in ordered]
            maxbit = max(v.bit_length() for v in vals)
            bit_positions = sorted(set(list(range(16)) + [maxbit - j for j in range(1, min(9, maxbit + 1))]))
            for k in bit_positions:
                if k >= 0:
                    yield f"{oname}:{field}:bit{k}", [(v >> k) & 1 for v in vals]
            med = sorted(vals)[len(vals) // 2]
            yield f"{oname}:{field}:gt_median", [1 if v > med else 0 for v in vals]
            yield f"{oname}:{field}:delta_gt0", [0] + [1 if vals[i] > vals[i - 1] else 0 for i in range(1, len(vals))]
        for a, b in [("c", "n"), ("c", "p"), ("c", "q"), ("cp", "cq"), ("p", "q"), ("sum", "diff")]:
            yield f"{oname}:{a}_low8_gt_{b}_low8", [1 if (r[a] & 0xff) > (r[b] & 0xff) else 0 for r in ordered]
            yield f"{oname}:{a}_xor_{b}:bit0", [((r[a] ^ r[b]) & 1) for r in ordered]


def build_streams(rows):
    seen = set()
    groups = defaultdict(list)
    for label, bits in make_base_channels(rows):
        for offset in range(8):
            b0 = bits[offset:]
            for invert in (False, True):
                b = [x ^ int(invert) for x in b0]
                length = len(b)
                full = bits_to_int(b)
                key = (length, full)
                if key in seen:
                    continue
                seen.add(key)
                groups[length].append({
                    "label": f"{label}:off={offset}:inv={invert}",
                    "full": full,
                    "pref32": prefix_value(b, 32),
                    "pref40": prefix_value(b, 40),
                })
    return groups


def consider(records, labels, full, length, pack_lsb, kind):
    blob = int_to_blob(full, length, lsb=pack_lsb)
    if b"NHNC{" in blob or b"nhnc{" in blob:
        OUTDIR.mkdir(exist_ok=True)
        (OUTDIR / f"hit_{len(records):04d}.bin").write_bytes(blob)
    rec = {
        "kind": kind,
        "pack": "lsb" if pack_lsb else "msb",
        "score": score_blob(blob),
        "labels": labels,
        "preview": printable(blob),
        "hex": blob[:96].hex(),
        "has_flag": (b"NHNC{" in blob or b"nhnc{" in blob),
    }
    records.append(rec)
    records.sort(key=lambda r: (not r["has_flag"], -r["score"]))
    del records[200:]


def main():
    rows = load_rows()
    groups = build_streams(rows)
    target32 = {
        False: prefix_value(target_bits("NHNC", lsb=False), 32),
        True: prefix_value(target_bits("NHNC", lsb=True), 32),
    }
    target40 = {
        False: prefix_value(target_bits("NHNC{", lsb=False), 40),
        True: prefix_value(target_bits("NHNC{", lsb=True), 40),
    }
    records = []
    stats = {"groups": {str(k): len(v) for k, v in groups.items()}, "pair40": 0, "pair32": 0, "triple40": 0, "triple32": 0}
    for length, streams in sorted(groups.items(), reverse=True):
        maps40 = defaultdict(list)
        maps32 = defaultdict(list)
        for idx, st in enumerate(streams):
            maps40[st["pref40"]].append(idx)
            maps32[st["pref32"]].append(idx)
        for pack_lsb in (False, True):
            t40 = target40[pack_lsb]
            t32 = target32[pack_lsb]
            for i, a in enumerate(streams):
                need40 = a["pref40"] ^ t40
                for j in maps40.get(need40, [])[:20]:
                    if j <= i:
                        continue
                    b = streams[j]
                    stats["pair40"] += 1
                    consider(records, [a["label"], b["label"]], a["full"] ^ b["full"], length, pack_lsb, "pair40")
                need32 = a["pref32"] ^ t32
                for j in maps32.get(need32, [])[:20]:
                    if j <= i:
                        continue
                    b = streams[j]
                    stats["pair32"] += 1
                    consider(records, [a["label"], b["label"]], a["full"] ^ b["full"], length, pack_lsb, "pair32")

            # Three-feature search constrained to exact first 32 bits. Cap per bucket
            # to keep random prefix collisions from dominating.
            for i, a in enumerate(streams):
                for j in range(i + 1, len(streams)):
                    b = streams[j]
                    need40 = a["pref40"] ^ b["pref40"] ^ t40
                    for k in maps40.get(need40, [])[:4]:
                        if k <= j:
                            continue
                        c = streams[k]
                        stats["triple40"] += 1
                        consider(records, [a["label"], b["label"], c["label"]], a["full"] ^ b["full"] ^ c["full"], length, pack_lsb, "triple40")
                    need = a["pref32"] ^ b["pref32"] ^ t32
                    for k in maps32.get(need, [])[:4]:
                        if k <= j:
                            continue
                        c = streams[k]
                        stats["triple32"] += 1
                        consider(records, [a["label"], b["label"], c["label"]], a["full"] ^ b["full"] ^ c["full"], length, pack_lsb, "triple32")
                    if stats["triple32"] > 5000:
                        break
                if stats["triple32"] > 5000:
                    break
    lines = ["stats=" + json.dumps(stats, sort_keys=True), "", "TOP:"]
    for rec in records:
        lines.append(json.dumps(rec, sort_keys=True))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print(json.dumps(stats, sort_keys=True))
    for rec in records[:40]:
        print(json.dumps(rec, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())
