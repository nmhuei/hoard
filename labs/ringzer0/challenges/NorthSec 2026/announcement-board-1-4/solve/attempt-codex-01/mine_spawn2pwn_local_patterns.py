#!/usr/bin/env python3
from pathlib import Path
import re

root = Path("/work/..")
patterns = [
    re.compile(r"\$spawn2pwn\s+spawn\s+(\d+)", re.I),
    re.compile(r"\b(?:10|172|192)\.\d+\.\d+\.\d+\b"),
    re.compile(r"https?://(?:\d{1,3}\.){3}\d{1,3}[^\s)\"']*"),
    re.compile(r"\b[a-z0-9.-]+\.spawn2pwn[^\s)\"']*", re.I),
]

for path in sorted(root.rglob("README.md")):
    try:
        text = path.read_text(errors="replace")
    except OSError:
        continue
    if "spawn2pwn" not in text.lower() and "Spawn2Pwn" not in text:
        continue
    hits = []
    for pat in patterns:
        hits.extend(m.group(0) for m in pat.finditer(text))
    if hits:
        print(f"## {path}")
        for h in sorted(set(hits)):
            print(h)
