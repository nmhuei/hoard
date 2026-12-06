#!/usr/bin/env python3
"""Try a small fixed set of likely RingZer0 handout URLs for the known MD5 name."""
from __future__ import annotations

import hashlib
import urllib.error
import urllib.request


MD5 = "c37ae76a4680ae603133e403db58f082"
URLS = [
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    f"https://ringzer0ctf.com/download/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/download/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/355/download",
    f"https://ringzer0ctf.com/challenges/355/download/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/355/{MD5}.zip",
]


def fetch(url: str) -> tuple[int | str, str, str, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-recon/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.headers.get("content-type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.headers.get("content-type", ""), e.read()


for url in URLS:
    status, final_url, ctype, body = fetch(url)
    digest = hashlib.sha256(body).hexdigest()
    print(f"{status} {ctype} bytes={len(body)} sha256={digest}")
    print(f"URL {url}")
    print(f"FINAL {final_url}")
    print(body[:120].decode(errors="replace").replace("\n", "\\n"))
    print("----")
