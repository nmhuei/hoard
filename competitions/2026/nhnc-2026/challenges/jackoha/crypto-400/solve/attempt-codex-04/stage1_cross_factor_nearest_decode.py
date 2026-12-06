#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "stage1_output.txt"
FACTORS = HERE / "stage1_factors_for_mt.json"
REPORT = HERE / "stage1_cross_factor_nearest_decode_report.txt"


def load_rows():
    pairs = ast.literal_eval(DATA.read_text())
    cache = {r["i"]: r for r in json.loads(FACTORS.read_text())}
    rows = []
    for i, (c, n) in enumerate(pairs):
        p, q = cache[i]["p"], cache[i]["q"]
        rows.append({"i": i, "c": c, "n": n, "p": p, "q": q, "sum": p + q, "diff": q - p})
    return rows


def nearest_shift(x, fac):
    rem = x % fac
    return -rem if rem <= fac - rem else fac - rem


def printable(blob, limit=180):
    return "".join(chr(b) if 32 <= b <= 126 else "." for b in blob[:limit])


def score(blob):
    if not blob:
        return 0
    useful = b"NHNC{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
    return sum(32 <= b <= 126 for b in blob) / len(blob) + 0.25 * sum(b in useful for b in blob) / len(blob)


def emit(records, label, blob):
    records.append((score(blob), label, printable(blob), blob[:120].hex(), bool(re.search(rb"(?i)NHNC\{", blob))))


def main():
    rows = load_rows()
    factors = [(r["p"], r["i"], "p") for r in rows] + [(r["q"], r["i"], "q") for r in rows]
    transforms = {
        "c": lambda r: r["c"],
        "n_minus_c": lambda r: r["n"] - r["c"],
        "c_plus_diff": lambda r: r["c"] + r["diff"],
        "c_minus_diff": lambda r: r["c"] - r["diff"],
        "c_plus_sum": lambda r: r["c"] + r["sum"],
        "c_minus_sum": lambda r: r["c"] - r["sum"],
    }
    records = []
    summaries = []
    for tname, fn in transforms.items():
        nearest = []
        for r in rows:
            best = None
            x = fn(r)
            for fac, owner_i, which in factors:
                if owner_i == r["i"]:
                    continue
                sh = nearest_shift(x, fac)
                item = (abs(sh), sh, owner_i, which, fac)
                if best is None or item < best:
                    best = item
            nearest.append(best)
        summaries.append((tname, min(v[0] for v in nearest), sorted(v[0] for v in nearest)[len(nearest)//2], sum(1 for v in nearest if v[0] <= 256), sum(1 for v in nearest if v[0] <= 65536)))
        for limit in (256, 65536):
            blob = bytes(((abs(sh) & 0xff) if dist <= limit else ord(".")) for dist, sh, _oi, _w, _f in nearest)
            emit(records, f"{tname}:abs_shift_lowbyte_under_{limit}", blob)
            blob = bytes((((sh + 256) & 0xff) if dist <= limit else ord(".")) for dist, sh, _oi, _w, _f in nearest)
            emit(records, f"{tname}:signed_shift_lowbyte_under_{limit}", blob)
            blob = bytes(((oi & 0xff) if dist <= limit else ord(".")) for dist, _sh, oi, _w, _f in nearest)
            emit(records, f"{tname}:owner_index_lowbyte_under_{limit}", blob)
        # Bitstreams for "near a cross factor".
        for threshold in (256, 4096, 65536, 1048576):
            bits = [1 if dist <= threshold else 0 for dist, _sh, _oi, _w, _f in nearest]
            for inv in (False, True):
                bb = [b ^ int(inv) for b in bits]
                for off in range(8):
                    out = bytearray()
                    for i in range(off, len(bb) - 7, 8):
                        v = 0
                        for bit in bb[i:i+8]:
                            v = (v << 1) | bit
                        out.append(v)
                    emit(records, f"{tname}:near_bits_le_{threshold}:inv={inv}:off={off}", bytes(out))
    records.sort(reverse=True)
    lines = ["summaries:"]
    for s in summaries:
        lines.append(json.dumps({"transform": s[0], "min_abs_shift": s[1], "median_abs_shift": s[2], "count_le_256": s[3], "count_le_65536": s[4]}))
    lines += ["", f"tested={len(records)}", "HITS:"]
    for rec in records:
        if rec[4]:
            lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3]}))
    lines += ["", "TOP:"]
    for rec in records[:100]:
        lines.append(json.dumps({"score": rec[0], "label": rec[1], "preview": rec[2], "hex": rec[3], "has_flag": rec[4]}))
    REPORT.write_text("\n".join(lines) + "\n")
    print(REPORT)
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    raise SystemExit(main())
