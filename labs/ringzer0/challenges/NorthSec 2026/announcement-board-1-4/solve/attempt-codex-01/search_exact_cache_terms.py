#!/usr/bin/env python3
from pathlib import Path
import re

roots = [
    Path.home() / "Library/Caches/Google/Chrome/Default/Cache/Cache_Data",
    Path.home() / "Library/Application Support/Google/Chrome/Default/Service Worker/CacheStorage",
]
terms = [b"Announcement Board", b"spawn2pwn", b"spawn 14", b"Axolotzl", b"challenges/420"]
url_re = re.compile(rb"https?://[A-Za-z0-9./:_?=&%-]+")
for root in roots:
    if not root.exists():
        continue
    print(f"## {root}")
    total = 0
    for path in root.rglob("*"):
        if not path.is_file() or path.stat().st_size > 20_000_000:
            continue
        try:
            data = path.read_bytes()
        except OSError:
            continue
        if not any(t.lower() in data.lower() for t in terms):
            continue
        total += 1
        print(f"FILE {path} size={len(data)}")
        for t in terms:
            idx = data.lower().find(t.lower())
            if idx >= 0:
                lo = max(0, idx - 300)
                hi = min(len(data), idx + 700)
                snippet = data[lo:hi].decode("utf-8", "replace")
                snippet = re.sub(r"([?&][^=]{0,32}=)[^&\\s\"']+", r"\1<redacted>", snippet)
                print(f"TERM {t.decode()}: {snippet}")
        urls = sorted(set(u.decode("utf-8", "replace") for u in url_re.findall(data)))
        for u in urls[:50]:
            if any(x in u.lower() for x in ["ringzer0", "spawn", "challenge", "announcement"]):
                print("URL", re.sub(r"([?&][^=]{0,32}=)[^&]+", r"\1<redacted>", u))
    print(f"files={total}")
