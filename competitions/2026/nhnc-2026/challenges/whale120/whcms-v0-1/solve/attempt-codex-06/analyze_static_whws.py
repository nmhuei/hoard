#!/usr/bin/env python3
import json
import re
from pathlib import Path


ATT = Path("/work/solve/attempt-codex-06") if Path("/work").exists() else Path(__file__).resolve().parent
STATIC = ATT / "static"
OBJD = STATIC / "objdump_d_intel.txt"
STRINGS = STATIC / "strings_tx.txt"
OUT = STATIC / "static_pwn_findings.json"
OUT_MD = STATIC / "static_pwn_findings.md"


TERMS = [
    "auth",
    "process",
    "message",
    "whale",
    "admin",
    "member",
    "token",
    "name",
    "not allowed",
    "auth required",
    "bad request",
    "ffmpeg -y -loglevel error",
    "%s/%s/%s-%s/%u",
]

RISK_CALLS = [
    "strcpy",
    "strncpy",
    "strcat",
    "strncat",
    "sprintf",
    "snprintf",
    "memcpy",
    "memmove",
    "strdup",
    "malloc",
    "calloc",
    "realloc",
    "json_object_get_string",
    "json_object_get",
    "json_tokener_parse",
    "strcmp",
    "strncmp",
    "strlen",
    "system",
]


def read(path):
    return path.read_text(errors="replace") if path.exists() else ""


def parse_objdump(text):
    rows = []
    current_func = None
    lines = text.splitlines()
    func_re = re.compile(r"^([0-9a-f]+) <([^>]+)>:")
    insn_re = re.compile(r"^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2}\s+)+\s*(.*)$")
    for idx, line in enumerate(lines):
        m = func_re.match(line)
        if m:
            current_func = {"addr": int(m.group(1), 16), "name": m.group(2)}
            continue
        im = insn_re.match(line)
        if not im:
            continue
        rows.append(
            {
                "line": idx + 1,
                "addr": int(im.group(1), 16),
                "text": im.group(2).strip(),
                "func": current_func,
                "raw": line,
            }
        )
    return rows, lines


def context(lines, lineno, radius=9):
    lo = max(0, lineno - radius - 1)
    hi = min(len(lines), lineno + radius)
    return lines[lo:hi]


def string_hits(strings_text):
    hits = []
    for line in strings_text.splitlines():
        low = line.lower()
        if any(term.lower() in low for term in TERMS):
            hits.append(line)
    return hits


def call_hits(rows, lines):
    hits = []
    for row in rows:
        text = row["text"]
        if "call" not in text:
            continue
        if any(name in text for name in RISK_CALLS):
            hits.append(
                {
                    "addr": f"0x{row['addr']:x}",
                    "func": row["func"],
                    "text": text,
                    "context": context(lines, row["line"], 5),
                }
            )
    return hits


def range_lines(rows, lines, lo, hi):
    return [row["raw"] for row in rows if lo <= row["addr"] <= hi]


def branch_slices(rows, lines):
    # Prior attempts identified the single client handler around 0x4150.
    slices = {
        "handler_dispatch": (0x4150, 0x4A30),
        "auth_branch": (0x4A30, 0x4F7A),
        "process_branch": (0x4F7B, 0x55D0),
        "filesystem_walk": (0x5300, 0x55D0),
    }
    return {name: range_lines(rows, lines, lo, hi) for name, (lo, hi) in slices.items()}


def suspicious_stack_writes(rows, lines):
    hits = []
    for i, row in enumerate(rows):
        t = row["text"]
        # Writes through base/indexed pointers near calls often expose struct/stack-copy sites.
        if not re.search(r"\bmov\s+(BYTE|WORD|DWORD|QWORD) PTR \[", t):
            continue
        if "rbp-" in t or "rbp+" in t or "rsp+" in t or "r12+" in t or "r13+" in t or "r14+" in t or "r15+" in t:
            hits.append(
                {
                    "addr": f"0x{row['addr']:x}",
                    "func": row["func"],
                    "text": t,
                    "context": context(lines, row["line"], 4),
                }
            )
    return hits


def main():
    obj = read(OBJD)
    strings_text = read(STRINGS)
    rows, lines = parse_objdump(obj)
    calls = call_hits(rows, lines)
    slices = branch_slices(rows, lines)

    result = {
        "inputs": {"objdump": str(OBJD), "strings": str(STRINGS)},
        "string_hits": string_hits(strings_text),
        "risk_call_count": len(calls),
        "risk_calls": calls,
        "suspicious_stack_write_count": len(suspicious_stack_writes(rows, lines)),
        "suspicious_stack_writes": suspicious_stack_writes(rows, lines)[:120],
        "slices": slices,
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")

    md = ["# Static whws pwn audit", ""]
    md.append("## String hits")
    for h in result["string_hits"]:
        md.append(f"- `{h}`")
    md.append("")
    md.append("## Risk calls")
    for h in calls:
        md.append(f"- `{h['addr']}` `{h['text']}`")
    md.append("")
    md.append("## Branch slices")
    for name, lines_ in slices.items():
        md.append(f"### {name}")
        md.extend(f"    {line}" for line in lines_[:220])
        if len(lines_) > 220:
            md.append(f"    ... truncated {len(lines_) - 220} more lines ...")
    OUT_MD.write_text("\n".join(md) + "\n")

    print(json.dumps({"risk_calls": len(calls), "string_hits": len(result["string_hits"]), "out": str(OUT)}, indent=2))


if __name__ == "__main__":
    main()
