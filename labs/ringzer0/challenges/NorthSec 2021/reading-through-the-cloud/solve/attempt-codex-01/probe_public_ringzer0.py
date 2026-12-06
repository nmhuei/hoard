#!/usr/bin/env python3
"""Read-only probe of public RingZer0 metadata/writeup endpoints for challenge 355."""
from __future__ import annotations

import json
import urllib.error
import urllib.request


URLS = [
    "https://ringzer0ctf.com/api/challenge/info/355",
    "https://ringzer0ctf.com/api/challenge/writeups/355",
    "https://ringzer0ctf.com/api/challenges/355/writeups",
    "https://ringzer0ctf.com/api/writeups/355",
    "https://ringzer0ctf.com/writeups/355",
]


def fetch(url: str) -> tuple[int | str, str, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-recon/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.headers.get("content-type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("content-type", ""), e.read()


for url in URLS:
    status, ctype, body = fetch(url)
    print(f"URL {url}")
    print(f"STATUS {status} TYPE {ctype} BYTES {len(body)}")
    if "json" in ctype:
        try:
            data = json.loads(body)
            print(json.dumps(data, indent=2)[:4000])
        except Exception as exc:  # noqa: BLE001
            print(f"JSON parse error: {exc}")
            print(body[:1000].decode(errors="replace"))
    else:
        text = body[:2000].decode(errors="replace")
        print(text)
    print("----")
