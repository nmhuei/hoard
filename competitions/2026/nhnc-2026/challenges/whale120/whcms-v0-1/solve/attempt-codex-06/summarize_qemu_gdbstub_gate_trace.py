#!/usr/bin/env python3
import json
import re
from collections import Counter
from pathlib import Path

OUT = Path("/work/solve/attempt-codex-06/breakpoint_trace")
if not OUT.exists():
    OUT = Path(__file__).resolve().parent / "breakpoint_trace"

log = (OUT / "gate_trace.log").read_text(errors="replace") if (OUT / "gate_trace.log").exists() else ""
client_lines = []
if (OUT / "client_events.jsonl").exists():
    for line in (OUT / "client_events.jsonl").read_text(errors="replace").splitlines():
        try:
            client_lines.append(json.loads(line))
        except Exception:
            client_lines.append({"raw": line})

hit_counter = Counter()
for m in re.finditer(r"^HIT ([^ ]+)", log, re.M):
    hit_counter[m.group(1)] += 1

by_case = {}
for ev in client_lines:
    label = ev.get("label", "unknown")
    by_case.setdefault(label, {"sent": [], "recv": []})
    if ev.get("kind") == "send":
        by_case[label]["sent"].append(ev.get("value"))
    elif ev.get("kind") == "recv":
        by_case[label]["recv"].append(ev.get("value"))

flag_values = [int(x) for x in re.findall(r"auth_flag=(-?\d+)", log)]
summary = {
    "entry_seen": "ENTRY pc=" in log,
    "hit_counts": dict(hit_counter),
    "auth_flag_values_logged": sorted(set(flag_values)),
    "client_recv_by_case": {k: v["recv"] for k, v in by_case.items()},
    "early_exit": (OUT / "early_exit.txt").read_text(errors="replace").strip() if (OUT / "early_exit.txt").exists() else None,
}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

lines = [
    "# Qemu Gdbstub Gate Trace",
    "",
    f"- entry_seen: `{summary['entry_seen']}`",
    f"- hit_counts: `{summary['hit_counts']}`",
    f"- auth_flag_values_logged: `{summary['auth_flag_values_logged']}`",
    f"- early_exit: `{summary['early_exit']}`",
    "",
    "## Client Responses",
]
for label, recvs in summary["client_recv_by_case"].items():
    lines.append(f"- `{label}`: `{recvs}`")
lines += ["", "## First Gate Log Lines"]
for line in log.splitlines():
    if line.startswith("ENTRY ") or line.startswith("HIT ") or line.startswith("  username=") or line.startswith("  role="):
        lines.append(f"- `{line[:240]}`")
        if len(lines) > 80:
            break
(OUT / "summary.md").write_text("\n".join(lines) + "\n")
print((OUT / "summary.md").read_text())
