#!/usr/bin/env python3
"""Regenerate SUBMIT-QUEUE.md — every RingZer0 challenge with a self-verified candidate flag not yet marked solved.
Run standalone (`python3 competitions/ringzer0/genqueue.py`) or from the sweep Monitor on each new FLAG event."""
import glob, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
rows = []
for m in sorted(glob.glob(os.path.join(BASE, "challenges", "*", "*", "meta.yml"))):
    d = open(m).read()
    flag = re.search(r'^flag:\s*"?(.*?)"?\s*$', d, re.M).group(1)
    status = re.search(r'^status:\s*(\S+)', d, re.M).group(1)
    if not flag or status == "solved":
        continue
    dd = os.path.dirname(m)
    name = re.search(r'^name:\s*(.+)$', d, re.M).group(1)
    cat = os.path.basename(os.path.dirname(dd))
    cid = re.search(r'challenges/(\d+)', open(os.path.join(dd, "README.md")).read())
    cid = cid.group(1) if cid else "?"
    rows.append((cat, name, cid, flag))

out = ["# RingZer0 — flags to submit (candidates)", "",
       f"{len(rows)} self-verified flag(s) awaiting submission. Submit at `ringzer0ctf.com/challenges/<id>`; "
       "tell me which landed and I mark them solved. Auto-refreshed by the sweep Monitor on each new flag.", "",
       "| Challenge | Category | id | Flag |", "|---|---|---|---|"]
for cat, name, cid, flag in rows:
    out.append(f"| {name} | {cat} | {cid} | `{flag}` |")
open(os.path.join(BASE, "SUBMIT-QUEUE.md"), "w").write("\n".join(out) + "\n")
print(f"{len(rows)} candidates written to SUBMIT-QUEUE.md")
