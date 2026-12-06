#!/usr/bin/env python3
"""Try public RingZer0 writeup routes for the known writeup IDs."""
from __future__ import annotations

import re
import urllib.error
import urllib.request


ROUTES = []
for wid in ("12954", "13503"):
    ROUTES.extend(
        [
            f"https://ringzer0ctf.com/writeups/{wid}",
            f"https://ringzer0ctf.com/challenges/wu/355/?doc={wid}",
            f"https://ringzer0ctf.com/challenges/355/writeup/{wid}",
            f"https://ringzer0ctf.com/api/writeup/{wid}",
            f"https://ringzer0ctf.com/api/writeups/{wid}",
        ]
    )


def fetch(url: str) -> tuple[int | str, str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-recon/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.read().decode(errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read().decode(errors="replace")


for route in ROUTES:
    status, final_url, text = fetch(route)
    title = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    marker = re.search(r"Reading Through the Cloud|c37ae76|exif|zip|flag|FLAG-", text, re.I)
    print(f"URL {route}")
    print(f"STATUS {status} FINAL {final_url} BYTES {len(text)}")
    print(f"TITLE {title.group(1).strip() if title else '-'}")
    print(f"MARKER {marker.group(0) if marker else '-'}")
    if marker:
        start = max(0, marker.start() - 800)
        end = min(len(text), marker.end() + 2500)
        snippet = re.sub(r"<[^>]+>", " ", text[start:end])
        snippet = re.sub(r"\s+", " ", snippet)
        print(snippet[:3000])
    print("----")
