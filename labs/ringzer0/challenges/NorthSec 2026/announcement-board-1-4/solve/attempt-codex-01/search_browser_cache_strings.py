#!/usr/bin/env python3
from pathlib import Path
import re

roots = [
    Path.home() / "Library/Caches/Google/Chrome/Default/Cache",
    Path.home() / "Library/Caches/Google/Chrome/Default/Code Cache",
    Path.home() / "Library/Application Support/Google/Chrome/Default/Service Worker/CacheStorage",
]
needle = re.compile(rb"(Announcement Board|spawn2pwn|challenges/420|FLAG-[A-Za-z0-9_{}-]+|https?://[A-Za-z0-9./:_-]+)", re.I)
for root in roots:
    if not root.exists():
        continue
    print(f"## {root}")
    found = 0
    for path in root.rglob("*"):
        if not path.is_file() or path.stat().st_size > 5_000_000:
            continue
        try:
            data = path.read_bytes()
        except OSError:
            continue
        matches = needle.findall(data)
        if not matches:
            continue
        rendered = []
        for m in matches[:20]:
            s = m.decode("utf-8", "replace")
            if "cookie" in s.lower() or "api" in s.lower() and "key" in s.lower():
                continue
            rendered.append(s)
        if rendered:
            print(path)
            for s in sorted(set(rendered)):
                print("  ", s[:220])
            found += 1
    print(f"files_with_hits={found}")
