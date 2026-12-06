#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "native_file_sink_arg_audit"
DECOMP = ATTEMPT / "ghidra_whws_decompile_audit" / "decompiled.c"
R2_REPORT = ATTEMPT / "whws_main_server_audit" / "report.json"

SINK_RE = re.compile(r"\b(fopen|open|opendir|lstat|stat|access|readlink|system|popen|execve)\s*\(")
FUNC_MARKER_RE = re.compile(r"^===== FUNCTION ([^ ]+) ")


def load_lines() -> list[str]:
    return DECOMP.read_text(encoding="utf-8", errors="replace").splitlines()


def function_at(lines: list[str], idx: int) -> str:
    for j in range(idx, -1, -1):
        m = FUNC_MARKER_RE.match(lines[j].strip())
        if m:
            return m.group(1)
    return "<unknown>"


def context(lines: list[str], idx: int, radius: int = 10) -> str:
    lo = max(0, idx - radius)
    hi = min(len(lines), idx + radius + 1)
    return "\n".join(f"{i + 1:04d}: {lines[i]}" for i in range(lo, hi))


def classify(call: dict) -> dict:
    text = call["context"]
    line = call["line_text"]
    function = call["function"]
    sink = call["sink"]
    lower = text.lower()
    reason = []
    reach = "unknown"
    path_source = "unknown"
    if '"/proc/self/status"' in text or '"/proc/self/maps"' in text:
        reach = "startup/anti-debug"
        path_source = "fixed /proc path"
        reason.append("fixed procfs anti-debug read")
    if '"/dev/urandom"' in text:
        reach = "post-auth process helper"
        path_source = "fixed /dev/urandom"
        reason.append("random suffix source")
    if "param_1" in line and sink == "fopen" and function == "FUN_00103280":
        reach = "startup"
        path_source = "PUBLIC_KEY_PATH argument"
        reason.append("main calls this loader with PUBLIC_KEY_PATH")
    if sink in {"opendir", "lstat", "system"} and function == "FUN_00104150":
        reach = "post-auth whale/admin process branch"
        path_source = "UPLOAD_DIR/username/name-derived"
        reason.append("inside process/media branch after authenticated-state, role, and username gates")
        if "not allowed" in lower or "process" in lower or "ffmpeg" in lower:
            reason.append("near process branch strings")
    if "ffmpeg" in lower or "snprintf" in lower and sink == "system":
        path_source = "constructed ffmpeg command"
        reason.append("only shell sink")
    if not reason:
        reason.append("manual review required")
    if not function.startswith("FUN_") and call["line_no"] < 1000:
        reach = "import/plt stub"
        path_source = "import stub"
        reason = ["decompiler import wrapper, not app logic"]
    return {"reach": reach, "path_source": path_source, "reason": reason}


def collect() -> list[dict]:
    lines = load_lines()
    rows = []
    for i, line in enumerate(lines):
        m = SINK_RE.search(line)
        if not m:
            continue
        sink = m.group(1)
        # Skip declarations without a semicolon-free call body.
        stripped = line.strip()
        if stripped.endswith(")") and "{" not in stripped and i < len(lines) - 1 and lines[i + 1].strip() == "":
            continue
        rec = {
            "line_no": i + 1,
            "sink": sink,
            "function": function_at(lines, i),
            "line_text": stripped,
            "context": context(lines, i),
        }
        rec["classification"] = classify(rec)
        rows.append(rec)
    return rows


def r2_xrefs() -> dict:
    if not R2_REPORT.exists():
        return {}
    data = json.loads(R2_REPORT.read_text(encoding="utf-8"))
    out = {}
    for row in data.get("import_xrefs", []):
        sym = row.get("symbol", "")
        if any(sym.endswith("." + s) or sym == "sym.imp." + s for s in ["open", "fopen", "opendir", "lstat", "system"]):
            out[sym] = row.get("raw", "")
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    callsites = collect()
    app_calls = [
        row
        for row in callsites
        if row["classification"]["reach"] != "import/plt stub"
    ]
    summary = {
        "total_callsites_including_stubs": len(callsites),
        "app_callsite_count": len(app_calls),
        "app_calls": [
            {
                "line_no": r["line_no"],
                "sink": r["sink"],
                "function": r["function"],
                "line_text": r["line_text"],
                "classification": r["classification"],
            }
            for r in app_calls
        ],
        "preauth_dynamic_file_read_candidates": [
            r
            for r in app_calls
            if r["sink"] in {"open", "fopen", "opendir", "lstat", "stat", "access", "readlink"}
            and r["classification"]["reach"] not in {
                "startup",
                "startup/anti-debug",
                "post-auth process helper",
                "post-auth whale/admin process branch",
            }
        ],
        "shell_candidates": [
            r for r in app_calls if r["sink"] in {"system", "popen", "execve"}
        ],
        "r2_xrefs": r2_xrefs(),
    }
    report = {"callsites": callsites, "summary": summary}
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
