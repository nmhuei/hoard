#!/usr/bin/env python3
from __future__ import annotations

import codecs
import json
from pathlib import Path
import re


ATTEMPT = Path(__file__).resolve().parent
DIST = ATTEMPT / "handout_peek.tCNkO9" / "dist"
OUT = ATTEMPT / "entrypoint_literal_decode"


def decode_shell_esc(s: str) -> str:
    # The entrypoint helper feeds octal escaped strings to printf "%b".
    return codecs.decode(s, "unicode_escape")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    text = (DIST / "entrypoint.sh").read_text(errors="replace")
    rows = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in re.finditer(r"_x\s+'([^']+)'", line):
            raw = m.group(1)
            rows.append({"line": i, "raw": raw, "decoded": decode_shell_esc(raw), "line_text": line})
    decoded_script = text
    for row in rows:
        decoded_script = decoded_script.replace(f"_x '{row['raw']}'", json.dumps(row["decoded"]))
    report = {
        "decoded_literals": rows,
        "decoded_script": decoded_script,
        "interesting_decoded": [
            row for row in rows
            if any(term in row["decoded"].lower() for term in ["flag", "read", "debug", "secret", "sign", "whws", "whcms", "socket", "http"])
        ],
    }
    summary = {
        "literal_count": len(rows),
        "decoded_literals": rows,
        "interesting_decoded": report["interesting_decoded"],
    }
    (OUT / "decoded_entrypoint.sh").write_text(decoded_script)
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
