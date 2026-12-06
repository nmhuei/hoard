#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path("/Users/jeromequeck/CTF/competitions/ringzer0")
queue = ROOT / "SUBMIT-QUEUE.md"
text = queue.read_text(errors="replace") if queue.exists() else ""
flags = re.findall(r"`([^`]+)`", text)

print(f"queued_entries={len(flags)}")
print("prefix_counts:")
counts = {}
for f in flags:
    prefix = f.split("-", 1)[0] + "-" if "-" in f else "(no-dash)"
    counts[prefix] = counts.get(prefix, 0) + 1
for k, v in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
    print(f"  {k}: {v}")

answer = "Steve Jobs"
variants = [
    "FLAG-SteveJobs",
    "FLAG-Steve_Jobs",
    "FLAG-stevejobs",
    "FLAG-steve-jobs",
    "FLAG-steve_jobs",
    "FLAG-Steve_Jobs",
    "FLAG-StevenJobs",
    "FLAG-stevenjobs",
    "Steve Jobs",
]
print("candidate_variants:")
for v in variants:
    print(v)
