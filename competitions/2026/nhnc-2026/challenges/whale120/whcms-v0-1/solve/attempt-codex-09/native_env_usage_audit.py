#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "native_env_usage_audit"
DECOMP = ATTEMPT / "ghidra_whws_decompile_audit" / "decompiled.c"

CALL_RE = re.compile(r"\b(getenv|setenv|unsetenv|putenv)\s*\((.*)")
FUNC_MARKER_RE = re.compile(r"^===== FUNCTION ([^ ]+) ")
STRING_RE = re.compile(r'"([^"\\]*(?:\\.[^"\\]*)*)"')


def current_function(lines: list[str], idx: int) -> str:
    for j in range(idx, -1, -1):
        m = FUNC_MARKER_RE.match(lines[j].strip())
        if m:
            return m.group(1)
    return "<unknown>"


def context(lines: list[str], idx: int, radius: int = 8) -> str:
    lo = max(0, idx - radius)
    hi = min(len(lines), idx + radius + 1)
    return "\n".join(f"{i + 1:04d}: {lines[i]}" for i in range(lo, hi))


def classify(row: dict) -> dict:
    call = row["call"]
    arg = row["arg_text"]
    ctx = row["context"]
    strings = row["line_strings"]
    if call == "getenv" and strings:
        name = strings[0]
        if name in {"PUBLIC_KEY_PATH", "UPLOAD_DIR", "WS_SOCKET_PATH"}:
            return {"kind": "startup_config", "env": name, "risk": "expected fixed deployment config"}
    if call == "getenv" and ("LD_PRELOAD" in ctx or "LD_AUDIT" in ctx):
        return {"kind": "anti_debug", "env": "LD_PRELOAD/LD_AUDIT", "risk": "not request-controlled"}
    if call == "setenv" and strings and strings[0] == "PATH":
        return {"kind": "process_branch_path_hardening", "env": "PATH", "risk": "post-auth process branch only"}
    return {"kind": "manual_review", "env": strings[0] if strings else arg, "risk": "unknown"}


def main() -> int:
    lines = DECOMP.read_text(encoding="utf-8", errors="replace").splitlines()
    rows = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(("char * getenv(", "int setenv(", "int unsetenv(", "int putenv(")):
            continue
        m = CALL_RE.search(line)
        if not m:
            continue
        call = m.group(1)
        arg = m.group(2)
        ctx = context(lines, i)
        row = {
            "line_no": i + 1,
            "function": current_function(lines, i),
            "call": call,
            "arg_text": arg,
            "line_text": line.strip(),
            "line_strings": STRING_RE.findall(line),
            "strings": STRING_RE.findall(ctx),
            "context": ctx,
        }
        row["classification"] = classify(row)
        rows.append(row)
    high_risk = [
        r
        for r in rows
        if r["classification"]["kind"] == "manual_review"
        or any(x in json.dumps(r).lower() for x in ["flag", "secret", "debug", "trace", "shell", "cmd"])
    ]
    summary = {
        "env_call_count": len(rows),
        "calls": [
            {
                "line_no": r["line_no"],
                "function": r["function"],
                "call": r["call"],
                "line_text": r["line_text"],
                "classification": r["classification"],
            }
            for r in rows
        ],
        "high_risk_or_unknown": [
            {
                "line_no": r["line_no"],
                "function": r["function"],
                "call": r["call"],
                "line_text": r["line_text"],
                "classification": r["classification"],
            }
            for r in high_risk
        ],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps({"rows": rows, "summary": summary}, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
