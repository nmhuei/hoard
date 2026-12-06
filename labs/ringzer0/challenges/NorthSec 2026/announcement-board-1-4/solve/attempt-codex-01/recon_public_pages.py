#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
import urllib.request


URLS = [
    "https://ringzer0ctf.com/spawn2pwn",
    "https://ringzer0ctf.com/challenges/420",
    "https://ringzer0ctf.com/challenges",
]


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = resp.read()
        print(f"URL {url} status={resp.status} final={resp.url} bytes={len(data)}")
        return data.decode("utf-8", "replace")


def main() -> int:
    for url in URLS:
        try:
            text = fetch(url)
        except Exception as exc:
            print(f"ERR {url}: {exc}")
            continue
        for pat in [r"https?://[^\s\"'<>]+", r"spawn2pwn[^\n<]{0,160}", r"FLAG-[A-Za-z0-9_-]+"]:
            hits = sorted(set(re.findall(pat, text, flags=re.I)))
            if hits:
                print(f"pattern {pat}:")
                for hit in hits[:20]:
                    print("  ", hit)
        print("title/snippet:", re.sub(r"\s+", " ", text[:1000]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
