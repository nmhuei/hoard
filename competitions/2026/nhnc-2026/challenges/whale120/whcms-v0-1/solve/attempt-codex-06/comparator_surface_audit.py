#!/usr/bin/env python3
import json
import re
from pathlib import Path


ATT = Path(__file__).resolve().parent
HANDLER = ATT / "static" / "r2_handler_pdr_0x4150.txt"
TYPE_TABLE = ATT / "static" / "decoded_type_table.json"
OUT = ATT / "comparator_surface_audit"


def addr_of(line):
    m = re.search(r"0x([0-9a-fA-F]{8})", line)
    return int(m.group(1), 16) if m else None


def parse_mov_esi(line):
    m = re.search(r"mov esi, (0x[0-9a-fA-F]+|\d+)", line)
    if not m:
        return None
    return int(m.group(1), 0)


def context(lines, idx, radius=4):
    return [l.rstrip() for l in lines[max(0, idx - radius): min(len(lines), idx + radius + 1)]]


def main():
    lines = HANDLER.read_text(errors="replace").splitlines()
    try:
        decoded_raw = json.loads(TYPE_TABLE.read_text())
        id_to_text = {int(k): v for k, v in decoded_raw.items()}
    except Exception:
        id_to_text = {1: "auth", 2: "message", 4: "process", 5: "admin", 6: "whale", 7: "member"}

    calls = []
    last_esi = None
    for i, line in enumerate(lines):
        val = parse_mov_esi(line)
        if val is not None:
            last_esi = {"value": val, "addr": addr_of(line), "line": line.strip()}
        if "call fcn.000034b0" in line:
            call_addr = addr_of(line)
            entry = {
                "call_addr": f"0x{call_addr:x}" if call_addr is not None else None,
                "id": last_esi["value"] if last_esi else None,
                "text": id_to_text.get(last_esi["value"] if last_esi else -1),
                "mov_esi_addr": f"0x{last_esi['addr']:x}" if last_esi and last_esi["addr"] is not None else None,
                "mov_esi_line": last_esi["line"] if last_esi else None,
                "context": context(lines, i),
            }
            calls.append(entry)

    ids = sorted({c["id"] for c in calls if c["id"] is not None})
    report = {
        "calls": calls,
        "ids": ids,
        "decoded": {str(i): id_to_text.get(i) for i in ids},
        "hidden_or_unknown_ids": [i for i in ids if i not in id_to_text],
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    md = [
        "# Comparator Surface Audit",
        "",
        f"- comparator call count: `{len(calls)}`",
        f"- ids used: `{ids}`",
        f"- unknown ids: `{report['hidden_or_unknown_ids']}`",
        "",
        "## Calls",
    ]
    for c in calls:
        md.append(f"- `{c['call_addr']}` id `{c['id']}` -> `{c['text']}` from `{c['mov_esi_addr']}`")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print(json.dumps({
        "call_count": len(calls),
        "ids": ids,
        "decoded": report["decoded"],
        "hidden_or_unknown_ids": report["hidden_or_unknown_ids"],
    }, indent=2))


if __name__ == "__main__":
    main()
