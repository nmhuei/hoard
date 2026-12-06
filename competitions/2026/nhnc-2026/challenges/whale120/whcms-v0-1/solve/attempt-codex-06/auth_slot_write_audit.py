#!/usr/bin/env python3
import json
import re
from pathlib import Path


ATT = Path(__file__).resolve().parent
HANDLER = ATT / "static" / "r2_handler_pdr_0x4150.txt"
OUT = ATT / "auth_slot_write_audit"

TARGETS = {
    "auth_flag": ["var_60h", "[rsp + 0x60]"],
    "username": ["var_64h", "[rsp + 0x64]"],
    "role": ["var_84h", "[rsp + 0x84]"],
}


def addr_of(line):
    m = re.search(r"0x([0-9a-fA-F]{8})", line)
    return int(m.group(1), 16) if m else None


def context(lines, idx, radius=5):
    start = max(0, idx - radius)
    end = min(len(lines), idx + radius + 1)
    return lines[start:end]


def is_write_line(lines, idx):
    # r2 pdr annotates enough operands for a lightweight audit. We classify direct
    # writes and destination pointers handed to bounded snprintf as state writes.
    line = lines[idx]
    if re.search(r"\bmov\s+(?:dword|qword|byte|word) \[(?:var_60h|var_64h|var_84h|rsp \+ 0x(?:60|64|84))\]", line):
        return True
    if "lea rdi, [var_64h]" in line or "lea rdi, [var_84h]" in line:
        return any("call sym.imp.snprintf" in l for l in lines[idx : idx + 8])
    return False


def main():
    lines = HANDLER.read_text(errors="replace").splitlines()
    hits = []
    for i, line in enumerate(lines):
        labels = [name for name, needles in TARGETS.items() if any(n in line for n in needles)]
        if not labels:
            continue
        op_addr = addr_of(line)
        kind = "write_or_dest" if is_write_line(lines, i) else "read_or_compare"
        nearby_calls = [
            l.strip()
            for l in context(lines, i, 8)
            if "call " in l or "jmp " in l or "je " in l or "jne " in l
        ]
        hits.append(
            {
                "addr": f"0x{op_addr:x}" if op_addr is not None else None,
                "labels": labels,
                "kind": kind,
                "line": line.strip(),
                "context": [l.rstrip() for l in context(lines, i, 6)],
                "nearby_control": nearby_calls,
            }
        )

    process_gate = []
    for i, line in enumerate(lines):
        if "str._type_:_error___message_:_not_allowed_" in line or "str.whale" in line or "be05000000" in line or "be06000000" in line:
            a = addr_of(line)
            if a and 0x49a0 <= a <= 0x52c0:
                process_gate.append({"addr": f"0x{a:x}", "line": line.strip(), "context": [l.rstrip() for l in context(lines, i, 4)]})

    auth_success = [h for h in hits if h["kind"] == "write_or_dest" and h["addr"] and 0x5B00 <= int(h["addr"], 16) <= 0x5B45]
    suspicious_writes = [
        h
        for h in hits
        if h["kind"] == "write_or_dest"
        and h["addr"]
        and not (0x44F5 <= int(h["addr"], 16) <= 0x4512)  # zero initialization
        and not (0x5B00 <= int(h["addr"], 16) <= 0x5B45)  # verified auth success
    ]

    report = {
        "handler_dump": str(HANDLER.relative_to(ATT)),
        "hit_count": len(hits),
        "auth_success_writes": auth_success,
        "suspicious_writes_outside_init_or_auth_success": suspicious_writes,
        "process_gate_slice": process_gate,
        "all_hits": hits,
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")

    md = [
        "# Auth Slot Write Audit",
        "",
        f"- handler dump: `{report['handler_dump']}`",
        f"- target hit count: `{len(hits)}`",
        f"- suspicious writes outside init/auth-success: `{len(suspicious_writes)}`",
        "",
        "## Auth Success Writes",
    ]
    for hit in auth_success:
        md.append(f"- `{hit['addr']}` {'/'.join(hit['labels'])}: `{hit['line']}`")
    md.extend(["", "## Suspicious Writes Outside Init/Auth Success"])
    if suspicious_writes:
        for hit in suspicious_writes:
            md.append(f"- `{hit['addr']}` {'/'.join(hit['labels'])}: `{hit['line']}`")
    else:
        md.append("- none")
    md.extend(["", "## Process Gate Slice"])
    for hit in process_gate:
        md.append(f"- `{hit['addr']}` `{hit['line']}`")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")

    print(json.dumps({
        "hit_count": len(hits),
        "auth_success_write_count": len(auth_success),
        "suspicious_write_count": len(suspicious_writes),
        "process_gate_hit_count": len(process_gate),
    }, indent=2))


if __name__ == "__main__":
    main()
