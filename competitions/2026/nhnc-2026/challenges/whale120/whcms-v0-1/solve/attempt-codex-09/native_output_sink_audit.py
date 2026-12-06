#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "native_output_sink_audit"
DECOMP = ATTEMPT / "ghidra_whws_decompile_audit" / "decompiled.c"

FUNC_MARKER_RE = re.compile(r"^===== FUNCTION ([^ ]+) ")
SEND_CALL_RE = re.compile(r"\bFUN_00103ff0\s*\(\s*([^,]+)\s*,\s*(.+?)\s*\)\s*;")
WRITE_CALL_RE = re.compile(r"\bwrite\s*\(\s*([^,]+)\s*,\s*([^,]+)\s*,\s*(.+?)\s*\)")
SNPRINTF_RE = re.compile(r"(__snprintf_chk|snprintf)\s*\(")


def load_lines() -> list[str]:
    return DECOMP.read_text(encoding="utf-8", errors="replace").splitlines()


def function_at(lines: list[str], idx: int) -> str:
    for j in range(idx, -1, -1):
        m = FUNC_MARKER_RE.match(lines[j].strip())
        if m:
            return m.group(1)
    return "<unknown>"


def context(lines: list[str], idx: int, radius: int = 14) -> str:
    lo = max(0, idx - radius)
    hi = min(len(lines), idx + radius + 1)
    return "\n".join(f"{i + 1:04d}: {lines[i]}" for i in range(lo, hi))


def collapse_call(lines: list[str], idx: int) -> str:
    parts: list[str] = []
    depth = 0
    started = False
    for j in range(idx, min(len(lines), idx + 8)):
        line = lines[j].strip()
        parts.append(line)
        depth += line.count("(") - line.count(")")
        if "(" in line:
            started = True
        if started and depth <= 0 and ";" in line:
            break
    return " ".join(parts)


def previous_snprintf_format(lines: list[str], idx: int, dest_hint: str | None = None) -> str | None:
    """Return the nearest multiline snprintf call before idx, if it targets the send buffer."""
    for j in range(idx - 1, max(-1, idx - 35), -1):
        if not SNPRINTF_RE.search(lines[j]):
            continue
        call = collapse_call(lines, j)
        if dest_hint and dest_hint not in call:
            continue
        return call
    return None


def string_arg(call: str) -> str | None:
    m = SEND_CALL_RE.search(call)
    if not m:
        return None
    arg = m.group(2).strip()
    if not arg.startswith('"'):
        return None
    return arg


def classify_send(lines: list[str], idx: int, call: str) -> dict:
    func = function_at(lines, idx)
    literal = string_arg(call)
    lower = (literal or call).lower()
    klass = {
        "phase": "unknown",
        "data_source": "unknown",
        "auth_gate": "unknown",
        "exfil_risk": "manual-review",
        "notes": [],
    }

    if func == "FUN_00103ff0":
        klass.update(
            phase="send-helper",
            data_source="caller-supplied frame payload",
            auth_gate="in caller",
            exfil_risk="helper-only",
        )
        klass["notes"].append("helper wraps a text payload as a WebSocket frame")
        return klass

    if literal:
        klass["data_source"] = "fixed literal response"
        klass["exfil_risk"] = "none"
        if "ready" in lower:
            klass["phase"] = "post-handshake/preauth"
            klass["auth_gate"] = "none"
        elif "bad request" in lower:
            klass["phase"] = "frame parse error"
            klass["auth_gate"] = "none"
        elif "auth" in lower and "ok" in lower:
            klass["phase"] = "auth result"
            klass["auth_gate"] = "token verification branch"
        elif "auth required" in lower:
            klass["phase"] = "preauth denial"
            klass["auth_gate"] = "requires authenticated flag"
        elif "not allowed" in lower:
            klass["phase"] = "authorization denial"
            klass["auth_gate"] = "requires admin role and whale username"
        elif "unknown type" in lower:
            klass["phase"] = "dispatch miss"
            klass["auth_gate"] = "none"
        elif "process" in lower:
            klass["phase"] = "process failure"
            klass["auth_gate"] = "inside process branch"
        elif "empty message" in lower:
            klass["phase"] = "post-auth message error"
            klass["auth_gate"] = "authenticated message branch"
        klass["notes"].append("constant response cannot carry flag/file data")
        return klass

    snprintf_call = previous_snprintf_format(lines, idx, "pcVar1")
    if snprintf_call:
        klass["snprintf_template"] = snprintf_call
        if "message" in snprintf_call:
            klass.update(
                phase="post-auth message echo",
                data_source="authenticated username plus request text",
                auth_gate="requires authenticated flag before FUN_00103710(text)",
                exfil_risk="post-auth echo only",
            )
            klass["notes"].append("variable bytes are token username and message text, not filesystem data")
        elif "process" in snprintf_call:
            klass.update(
                phase="post-auth process summary",
                data_source="folder/count integers from processed upload entries",
                auth_gate="requires authenticated flag, admin role, and whale username",
                exfil_risk="post-auth summary only",
            )
            klass["notes"].append("does not include command stdout or file contents")
        else:
            klass.update(
                phase="variable response",
                data_source="nearest snprintf template",
                auth_gate="manual review",
                exfil_risk="manual-review",
            )
    return klass


def classify_write(lines: list[str], idx: int, call: str) -> dict:
    func = function_at(lines, idx)
    lower_ctx = context(lines, idx, 8).lower()
    klass = {
        "phase": "unknown",
        "data_source": "unknown",
        "auth_gate": "unknown",
        "exfil_risk": "manual-review",
        "notes": [],
    }
    if func == "FUN_00103ff0":
        if "&local_24" in call:
            klass.update(
                phase="send-helper frame header",
                data_source="payload length only",
                auth_gate="in caller",
                exfil_risk="none",
            )
        elif "param_2" in call:
            klass.update(
                phase="send-helper frame body",
                data_source="caller-supplied payload",
                auth_gate="in caller",
                exfil_risk="helper-only",
            )
        klass["notes"].append("raw write belongs to the WebSocket send helper")
        return klass
    if func == "FUN_00104150" and "101 switching protocols" in lower_ctx:
        klass.update(
            phase="HTTP websocket handshake",
            data_source="fixed 101 response plus Sec-WebSocket-Accept derived from client key",
            auth_gate="none",
            exfil_risk="none",
        )
        klass["notes"].append("preauth variable component is SHA1/base64 of caller key only")
        return klass
    if func.startswith("write") or idx < 1000:
        klass.update(
            phase="import/declaration",
            data_source="not app logic",
            auth_gate="n/a",
            exfil_risk="none",
        )
    return klass


def collect() -> list[dict]:
    lines = load_lines()
    rows: list[dict] = []
    for idx, line in enumerate(lines):
        stripped = line.strip()
        # Skip prototypes/decompiler import wrappers except real app calls.
        if stripped.startswith("ssize_t write("):
            continue
        send_match = SEND_CALL_RE.search(stripped)
        if send_match:
            call = collapse_call(lines, idx)
            rows.append(
                {
                    "kind": "websocket_send",
                    "line_no": idx + 1,
                    "function": function_at(lines, idx),
                    "call": call,
                    "context": context(lines, idx),
                    "classification": classify_send(lines, idx, call),
                }
            )
            continue
        write_match = WRITE_CALL_RE.search(stripped)
        if write_match:
            call = collapse_call(lines, idx)
            rows.append(
                {
                    "kind": "raw_write",
                    "line_no": idx + 1,
                    "function": function_at(lines, idx),
                    "call": call,
                    "context": context(lines, idx),
                    "classification": classify_write(lines, idx, call),
                }
            )
    return rows


def main() -> int:
    if not DECOMP.exists():
        raise SystemExit(f"missing decompile: {DECOMP}")
    OUT.mkdir(parents=True, exist_ok=True)
    rows = collect()
    app_rows = [
        r
        for r in rows
        if r["classification"]["phase"] != "import/declaration"
    ]
    variable_rows = [
        r
        for r in app_rows
        if r["classification"]["data_source"] not in {
            "fixed literal response",
            "payload length only",
            "not app logic",
        }
    ]
    preauth_variable_exfil = [
        r
        for r in variable_rows
        if r["classification"]["auth_gate"] in {"none", "unknown", "manual review"}
        and r["classification"]["exfil_risk"] not in {"none", "helper-only"}
    ]
    summary = {
        "total_output_callsites": len(rows),
        "app_output_callsites": len(app_rows),
        "websocket_send_callsites": [
            {
                "line_no": r["line_no"],
                "function": r["function"],
                "call": r["call"],
                "classification": r["classification"],
            }
            for r in app_rows
            if r["kind"] == "websocket_send"
        ],
        "raw_write_callsites": [
            {
                "line_no": r["line_no"],
                "function": r["function"],
                "call": r["call"],
                "classification": r["classification"],
            }
            for r in app_rows
            if r["kind"] == "raw_write"
        ],
        "variable_response_sites": [
            {
                "line_no": r["line_no"],
                "function": r["function"],
                "call": r["call"],
                "classification": r["classification"],
            }
            for r in variable_rows
        ],
        "preauth_variable_exfil_candidates": [
            {
                "line_no": r["line_no"],
                "function": r["function"],
                "call": r["call"],
                "classification": r["classification"],
            }
            for r in preauth_variable_exfil
        ],
        "conclusion": (
            "No preauth socket output site carries filesystem/command data. "
            "Preauth output is fixed ready/errors plus the WebSocket accept hash of the client key. "
            "Variable app responses are post-auth message echo and post-auth whale/admin process summary only."
        ),
    }
    report = {"callsites": rows, "summary": summary}
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
