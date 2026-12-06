#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "native_protocol_xref_audit"
ELF = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
R2 = os.environ.get("R2", "r2")
RABIN2 = os.environ.get("RABIN2", "rabin2")

NEEDLES = [
    '{"type":"ready"}',
    '{"type":"auth","ok":false}',
    '{"type":"auth","ok":true}',
    '{"type":"error","message":"auth required"}',
    '{"type":"error","message":"unknown type"}',
    '{"type":"error","message":"not allowed"}',
    '{"type":"process","ok":false}',
    '{"type":"process","ok":true',
    '{"type":"deb"',
    'token',
    'username',
    'role',
    'auth',
    'message',
    'process',
    'shell',
    'vm2',
    'aiwire',
    'shape',
    'readflag',
    '/flag.txt',
]


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def r2_cmd(commands: list[str], timeout: int = 120) -> subprocess.CompletedProcess[str]:
    cmd = [R2, "-2", "-q"]
    for c in commands:
        cmd += ["-c", c]
    cmd.append(str(ELF))
    return run(cmd, timeout=timeout)


def load_strings() -> list[dict]:
    got = run([RABIN2, "-zj", str(ELF)])
    try:
        parsed = json.loads(got.stdout)
    except json.JSONDecodeError:
        parsed = []
    rows = parsed.get("strings", parsed if isinstance(parsed, list) else [])
    return rows


def find_strings(rows: list[dict]) -> dict[str, list[dict]]:
    hits: dict[str, list[dict]] = {}
    for needle in NEEDLES:
        nh = []
        for row in rows:
            value = str(row.get("string") or row.get("text") or "")
            if needle in value:
                nh.append(row)
        hits[needle] = nh
    return hits


def xrefs_for_addresses(addrs: list[int]) -> dict[str, str]:
    if not addrs:
        return {}
    commands = ["aaa"]
    for addr in addrs:
        commands.append(f"axt @ {addr:#x}")
    got = r2_cmd(commands, timeout=180)
    chunks = {}
    cur = None
    for line in got.stdout.splitlines():
        if re.match(r"^(data|code|CALL|LEA|MOV|CMP|JMP|fcn|sym|0x)", line):
            chunks.setdefault(cur or "unbucketed", []).append(line)
    return {
        "stdout": got.stdout,
        "stderr": got.stderr,
        "returncode": got.returncode,
        "bucketed_preview": chunks,
    }


def disasm_main_handler_context() -> dict[str, str]:
    # Prior attempts identified 0x4150 as the message handler and 0x5e10 as the guard sink.
    commands = [
        "aaa",
        "s 0x4150",
        "pdf",
        "s 0x5e10",
        "pdf",
    ]
    got = r2_cmd(commands, timeout=180)
    return {"stdout": got.stdout, "stderr": got.stderr, "returncode": got.returncode}


def classify(hits: dict[str, list[dict]], xrefs: dict[str, str]) -> dict:
    live_protocol = {}
    metadata_only = {}
    stdout = re.sub(r"\x1b\[[0-9;:]*m", "", xrefs.get("stdout", "")).lower()
    for needle, rows in hits.items():
        addrs = []
        for row in rows:
            for key in ("vaddr", "paddr", "offset"):
                if key in row:
                    try:
                        addrs.append(int(row[key]))
                    except Exception:
                        pass
                    break
        has_reference_text = any(f"{addr:04x}" in stdout or f"{addr:x}" in stdout for addr in addrs)
        target = live_protocol if has_reference_text else metadata_only
        target[needle] = {
            "count": len(rows),
            "addresses": [f"{a:#x}" for a in addrs[:8]],
            "sample": [str(r.get("string") or r.get("text") or "")[:160] for r in rows[:3]],
        }
    return {"live_or_referenced": live_protocol, "metadata_or_unreferenced": metadata_only}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = load_strings()
    hits = find_strings(rows)
    addrs = []
    for rows_for_needle in hits.values():
        for row in rows_for_needle:
            if "vaddr" in row:
                addrs.append(int(row["vaddr"]))
            elif "paddr" in row:
                addrs.append(int(row["paddr"]))
    xrefs = xrefs_for_addresses(sorted(set(addrs)))
    context = disasm_main_handler_context()
    report = {
        "elf": str(ELF.relative_to(CHAL)),
        "string_hit_counts": {k: len(v) for k, v in hits.items()},
        "string_hits": hits,
        "xref_audit": xrefs,
        "handler_context": context,
        "classification": classify(hits, xrefs),
    }
    summary = {
        "hit_counts": report["string_hit_counts"],
        "referenced": report["classification"]["live_or_referenced"],
        "unreferenced": report["classification"]["metadata_or_unreferenced"],
        "handler_context_saved": "handler_context.txt",
        "xrefs_saved": "xrefs.txt",
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "xrefs.txt").write_text(xrefs.get("stdout", "") + "\nSTDERR:\n" + xrefs.get("stderr", ""))
    (OUT / "handler_context.txt").write_text(context.get("stdout", "") + "\nSTDERR:\n" + context.get("stderr", ""))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
