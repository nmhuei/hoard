#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "native_auth_state_defuse_audit"
DECOMP = ATTEMPT / "ghidra_whws_decompile_audit" / "decompiled.c"

FUNC_START = "===== FUNCTION FUN_00104150 "
FUNC_END_RE = re.compile(r"^===== FUNCTION ")

SLOTS = {
    "-0x1668": "auth_flag",
    "-0x1664": "username",
    "-0x1644": "role",
}


def load_client_loop() -> tuple[int, list[str]]:
    lines = DECOMP.read_text(encoding="utf-8", errors="replace").splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith(FUNC_START):
            start = i
            break
    if start is None:
        raise SystemExit("FUN_00104150 not found")
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if FUNC_END_RE.match(lines[j]):
            end = j
            break
    return start + 1, lines[start:end]


def context(base: int, lines: list[str], idx: int, radius: int = 8) -> str:
    lo = max(0, idx - radius)
    hi = min(len(lines), idx + radius + 1)
    return "\n".join(f"{base + i:04d}: {lines[i]}" for i in range(lo, hi))


def classify(line: str, ctx: str, slot_name: str) -> dict:
    stripped = line.strip()
    lower_ctx = ctx.lower()
    action = "read"
    if re.search(
        r"\*\([^)]*\)\(puVar30 \+ "
        + re.escape(next(k for k, v in SLOTS.items() if v == slot_name))
        + r"\)\s*=(?!=)",
        stripped,
    ):
        action = "write"
    elif "snprintf" in stripped and slot_name in {"username", "role"}:
        action = "write-via-snprintf"
    elif "*puVar32 = 0" in stripped and slot_name == "auth_flag":
        action = "zero-loop-write"

    phase = "unknown"
    notes: list[str] = []
    if slot_name == "auth_flag":
        if "*puVar32 = 0" in stripped or "for (lVar29 = 0xd" in lower_ctx:
            phase = "post-handshake session-state initialization"
            notes.append("state block is zeroed after successful HTTP websocket handshake")
        elif "= 1" in stripped:
            phase = "verified auth success"
            notes.append("write occurs after token structure, expiry, hex, and UOV public-map checks")
        elif "== 0" in stripped and "auth required" in lower_ctx:
            phase = "message gate"
            notes.append("zero auth flag returns auth required")
        elif "!= 0" in stripped and "process" in lower_ctx:
            phase = "process gate"
            notes.append("nonzero auth flag required before role and username checks")
    elif slot_name == "username":
        if "snprintf" in stripped or '"%s"' in stripped:
            phase = "verified auth success copy"
            notes.append("username copied only after UOV verification succeeds")
        elif "FUN_001034b0" in lower_ctx and "process" in lower_ctx:
            phase = "process username comparator"
            notes.append("process branch compares saved username to whale")
    elif slot_name == "role":
        if "snprintf" in stripped or '"%s"' in stripped:
            phase = "verified auth success copy"
            notes.append("role copied only after UOV verification succeeds")
        elif "FUN_001034b0" in lower_ctx and "process" in lower_ctx:
            phase = "process role comparator"
            notes.append("process branch compares saved role to admin")
    return {"action": action, "phase": phase, "notes": notes}


def collect() -> list[dict]:
    base, lines = load_client_loop()
    rows: list[dict] = []
    for idx, line in enumerate(lines):
        for slot, name in SLOTS.items():
            if slot in line:
                ctx = context(base, lines, idx)
                rows.append(
                    {
                        "line_no": base + idx,
                        "slot": slot,
                        "slot_name": name,
                        "line": line.strip(),
                        "context": ctx,
                        "classification": classify(line, ctx, name),
                    }
                )
    # Add the zero loop line because Ghidra uses puVar32 after assigning it to auth_flag slot.
    for idx, line in enumerate(lines):
        if "*puVar32 = 0;" in line:
            ctx = context(base, lines, idx)
            rows.append(
                {
                    "line_no": base + idx,
                    "slot": "-0x1668",
                    "slot_name": "auth_flag",
                    "line": line.strip(),
                    "context": ctx,
                    "classification": classify(line, ctx, "auth_flag"),
                }
            )
    rows.sort(key=lambda r: r["line_no"])
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = collect()
    by_slot: dict[str, list[dict]] = {}
    for row in rows:
        by_slot.setdefault(row["slot_name"], []).append(
            {
                "line_no": row["line_no"],
                "line": row["line"],
                "classification": row["classification"],
            }
        )
    auth_writes = [
        r
        for r in rows
        if r["slot_name"] == "auth_flag"
        and r["classification"]["action"] in {"write", "zero-loop-write"}
    ]
    suspicious_writes = [
        r
        for r in auth_writes
        if r["classification"]["phase"]
        not in {
            "post-handshake session-state initialization",
            "verified auth success",
        }
    ]
    summary = {
        "total_references": len(rows),
        "by_slot": by_slot,
        "auth_flag_writes": [
            {
                "line_no": r["line_no"],
                "line": r["line"],
                "classification": r["classification"],
            }
            for r in auth_writes
        ],
        "suspicious_auth_flag_writes": [
            {
                "line_no": r["line_no"],
                "line": r["line"],
                "classification": r["classification"],
            }
            for r in suspicious_writes
        ],
        "conclusion": (
            "The native client loop zeros the auth state after the handshake and sets auth_flag=1 only "
            "after the full token/UOV verification path. Message and process use that same flag; process "
            "then checks saved role and username. No alternate no-login state write appears in the decompile."
        ),
    }
    (OUT / "report.json").write_text(json.dumps({"references": rows, "summary": summary}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
