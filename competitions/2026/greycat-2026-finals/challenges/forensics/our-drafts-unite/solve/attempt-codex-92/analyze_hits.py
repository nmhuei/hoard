#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

MAGICS = {
    b"\x89PNG\r\n\x1a\n": "png",
    b"PK\x03\x04": "zip",
    b"BZh": "bzip2",
    b"\x1f\x8b": "gzip",
    b"%PDF": "pdf",
    b"RIFF": "riff",
    b"7z\xbc\xaf\x27\x1c": "7z",
    b"\xfd7zXZ\x00": "xz",
}
FLAG_RE = re.compile(rb"grey\{[^}\r\n]{1,200}\}", re.I)


def clean_csv(path: Path) -> list[dict[str, str]]:
    text = path.read_text(encoding="utf-8", errors="replace").replace("\x00", "\\0")
    rows = []
    for row in csv.DictReader(text.splitlines()):
        if not row.get("reason") or not row.get("ct") or not row.get("method"):
            continue
        rows.append(row)
    return rows


def classify_file(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    magic = ""
    for sig, label in MAGICS.items():
        if data.startswith(sig):
            magic = label
            break
        pos = data[:4096].find(sig)
        if pos >= 0:
            magic = f"{label}@{pos}"
            break
    flag = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(data)]
    return {
        "file": str(path),
        "len": len(data),
        "magic": magic,
        "flags": flag,
        "head_hex": data[:64].hex(),
    }


def main() -> int:
    out = Path("outputs")
    rows = clean_csv(out / "candidate_hits.csv")
    promoted = sorted((out / "promoted").glob("hit_*.bin"))
    classified = [classify_file(p) for p in promoted]
    interesting = [x for x in classified if x["magic"] or x["flags"]]
    summary = {
        "row_count": len(rows),
        "reason_counts": Counter(r["reason"].split(":", 1)[0] for r in rows).most_common(),
        "ct_counts": Counter(r["ct"] for r in rows).most_common(30),
        "method_counts": Counter(r["method"].split(":", 1)[0] for r in rows).most_common(30),
        "explicit_magic_rows": [r for r in rows if r["reason"].startswith("magic:")][:50],
        "explicit_flag_rows": [r for r in rows if r["reason"].startswith("flag:")][:50],
        "promoted_count": len(promoted),
        "promoted_interesting": interesting,
    }
    (out / "hit_analysis.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2)[:12000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
