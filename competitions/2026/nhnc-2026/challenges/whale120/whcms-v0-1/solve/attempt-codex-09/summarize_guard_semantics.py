#!/usr/bin/env python3
from __future__ import annotations

import collections
import json
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
SRC = ATTEMPT / "guard_shell_semantics_scan" / "semantic_hits.json"
OUT = ATTEMPT / "guard_shell_semantics_scan" / "aggregate_summary.json"
STRONG = {"slash-bin", "slash-sh", "sh-nul", "flag", "read", "cat", "exec", "NHNC", "ELF"}


def main() -> int:
    rows = json.loads(SRC.read_text())
    counter: collections.Counter[str] = collections.Counter()
    strong = []
    for row in rows:
        reasons = row["decoded_shell_reasons"] + row["vm_reasons"]
        counter.update(reasons)
        if STRONG.intersection(reasons):
            strong.append(row)
    summary = {
        "semantic_hit_count": len(rows),
        "reason_counts": dict(counter),
        "strong_marker_count": len(strong),
        "strong_marker_preview": strong[:10],
    }
    OUT.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
