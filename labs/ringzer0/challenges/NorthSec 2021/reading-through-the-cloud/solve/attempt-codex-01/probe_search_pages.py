#!/usr/bin/env python3
"""Bounded public search-page probes for exact artifact/writeup names."""
from __future__ import annotations

import html
import pathlib
import re
import subprocess
import urllib.parse


OUT = pathlib.Path("solve/attempt-codex-01/search_page_probe")
OUT.mkdir(exist_ok=True)

QUERIES = [
    '"Steganography-355-Reading Through the Cloud.pdf"',
    '"Reading Through the Cloud" "Steganography-355"',
    '"c37ae76a4680ae603133e403db58f082.zip"',
    '"c37ae76a4680ae603133e403db58f082"',
    '"Reading Through the Cloud" "zsteg"',
]


def urls_from(text: str) -> list[str]:
    raw = re.findall(r'https?://[^"\'<>\s)]+', text)
    cleaned: list[str] = []
    for u in raw:
        u = html.unescape(u)
        if "bing.com" in u or "duckduckgo.com" in u or "microsoft.com" in u:
            continue
        cleaned.append(u)
    return sorted(set(cleaned))


for idx, query in enumerate(QUERIES, 1):
    print(f"QUERY {query}")
    encoded = urllib.parse.quote_plus(query)
    engines = {
        "bing": f"https://www.bing.com/search?q={encoded}",
        "ddg": f"https://duckduckgo.com/html/?q={encoded}",
    }
    for name, url in engines.items():
        dest = OUT / f"{idx:02d}-{name}.html"
        proc = subprocess.run(
            ["curl", "-L", "--max-time", "12", "-A", "Mozilla/5.0 ctf-readonly-recon", "-sS", "-o", str(dest), url],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        text = dest.read_text(errors="replace") if dest.exists() else ""
        print(f"{name} rc={proc.returncode} bytes={len(text)} err={proc.stderr.strip()}")
        hits = urls_from(text)
        for hit in hits[:15]:
            print(f"  {hit}")
    print("----")
