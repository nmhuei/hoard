#!/usr/bin/env python3
import ast
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent


def parse_pairs(text):
    try:
        obj = ast.literal_eval(text)
        if isinstance(obj, list):
            pairs = []
            for row in obj:
                if isinstance(row, (list, tuple)) and len(row) == 2 and all(isinstance(x, int) for x in row):
                    pairs.append(tuple(row))
            if pairs:
                return pairs
    except Exception:
        pass
    nums = [int(x) for x in re.findall(r"\d+", text)]
    if len(nums) >= 2 and len(nums) % 2 == 0:
        return list(zip(nums[0::2], nums[1::2]))
    return []


def main():
    files = sorted(ROOT.glob("solve/attempt-*/stage1*output*.txt")) + sorted(ROOT.glob("solve/attempt-*/*chal1*.out"))
    records = []
    for p in files:
        if not p.is_file():
            continue
        data = p.read_bytes()
        text = data.decode("utf-8", errors="replace")
        pairs = parse_pairs(text)
        rec = {
            "path": str(p.relative_to(ROOT)),
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "pair_count": len(pairs),
        }
        if pairs:
            rec.update({
                "pairs_sha256": hashlib.sha256(repr(pairs).encode()).hexdigest(),
                "first_pair": pairs[0],
                "last_pair": pairs[-1],
                "unique_n": len({b for _, b in pairs}),
                "unique_c": len({a for a, _ in pairs}),
            })
        records.append(rec)

    by_pair_hash = {}
    for r in records:
        if "pairs_sha256" in r:
            by_pair_hash.setdefault(r["pairs_sha256"], []).append(r["path"])

    report = {"records": records, "pair_hash_groups": by_pair_hash}
    (ATTEMPT / "stage1_capture_inventory10.json").write_text(json.dumps(report, indent=2, default=str))
    print("CAPINV10_RECORDS", len(records))
    for r in records:
        print("FILE", r["path"], "bytes", r["bytes"], "pairs", r["pair_count"], "sha", r["sha256"][:16])
        if "pairs_sha256" in r:
            print(" PAIRS", r["pairs_sha256"][:16], "unique", r["unique_c"], r["unique_n"], "first", r["first_pair"], "last", r["last_pair"])
    print("CAPINV10_PAIR_GROUPS", len(by_pair_hash))
    for h, paths in by_pair_hash.items():
        print("GROUP", h[:16], len(paths), paths)


if __name__ == "__main__":
    main()
