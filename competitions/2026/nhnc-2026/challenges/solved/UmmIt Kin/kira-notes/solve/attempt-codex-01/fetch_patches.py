#!/usr/bin/env python3
import json
import re
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "github_patches"
OUT.mkdir(exist_ok=True)
commits = json.loads((Path(__file__).resolve().parent / "github_dump" / "commits.json").read_text())

for c in commits:
    sha = c["sha"]
    url = f"https://github.com/UmmItKin/Kira-Notes/commit/{sha}.patch"
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-kira-notes-analysis"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
            print(resp.status, sha, len(data), c["commit"]["message"].splitlines()[0])
    except Exception as exc:
        print("ERR", sha, exc)
        continue
    (OUT / f"{sha}.patch").write_bytes(data)

print("=== flag/secret grep ===")
pat = re.compile(rb"NHNC\{[^}]*\}|flag|nhnc|secret|password|proton|slmails|countdown|README|drive|token|key", re.I)
for p in sorted(OUT.glob("*.patch")):
    data = p.read_bytes()
    for m in pat.finditer(data):
        start = max(0, m.start() - 250)
        end = min(len(data), m.end() + 350)
        ctx = data[start:end].replace(b"\n", b"\\n")
        print(f"{p.name}:{m.start()}: {ctx.decode('utf-8', 'replace')}")
