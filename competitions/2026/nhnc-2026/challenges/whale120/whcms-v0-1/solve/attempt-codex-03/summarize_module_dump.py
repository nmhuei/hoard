#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> None:
    out = Path(sys.argv[1])
    dump = out / "dump"
    rows = []
    for p in sorted(dump.glob("*")):
        text = p.read_text(errors="replace")
        rows.append({"file": p.name, "size": p.stat().st_size, "preview": text[:500]})
    (out / "summary.json").write_text(json.dumps(rows, indent=2, sort_keys=True))
    for r in rows:
        print(f"## {r['file']} size={r['size']}")
        print(r["preview"].replace("\n", "\\n")[:700])


if __name__ == "__main__":
    main()
