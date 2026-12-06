#!/usr/bin/env python3
import re
from pathlib import Path
from urllib.parse import urljoin

import requests

ATTEMPT = Path(__file__).resolve().parent
BASE = "https://ringzer0ctf.com"
CHAL = "https://ringzer0ctf.com/challenges/51"
MD5 = "329d7767b42f3d8e9f498e98fbabc83c"

URLS = [
    CHAL,
    f"{CHAL}/",
    f"{CHAL}/download",
    f"{BASE}/download/{MD5}",
    f"{BASE}/download/{MD5}.zip",
    f"{BASE}/files/{MD5}",
    f"{BASE}/files/{MD5}.zip",
    f"{BASE}/challenges/51/{MD5}",
    f"{BASE}/challenges/51/{MD5}.zip",
    f"{BASE}/api/challenges/51",
    f"{BASE}/api/challenge/51",
    f"{BASE}/api/v1/challenges/51",
]


def describe(resp):
    ctype = resp.headers.get("content-type", "")
    clen = resp.headers.get("content-length", "")
    loc = resp.headers.get("location", "")
    head = resp.content[:64]
    return (
        f"{resp.status_code} final={resp.url} type={ctype!r} len={clen!r} "
        f"location={loc!r} head={head!r}"
    )


def main():
    s = requests.Session()
    s.headers["User-Agent"] = "ctf-intake-readonly/1.0"
    seen = set()
    found_links = []
    for url in URLS:
        if url in seen:
            continue
        seen.add(url)
        try:
            resp = s.get(url, allow_redirects=False, timeout=15)
        except Exception as exc:
            print(f"GET {url} ERROR {exc}")
            continue
        print(f"GET {url} -> {describe(resp)}")
        if b"PK\x03\x04" in resp.content[:8]:
            out = ATTEMPT / f"downloaded-{MD5}.zip"
            out.write_bytes(resp.content)
            print(f"SAVED {out} bytes={len(resp.content)}")
        text = ""
        if "text/html" in resp.headers.get("content-type", "") or resp.content.startswith(b"<!"):
            text = resp.text
        for href in re.findall(r'''href=["']([^"']+)["']''', text, flags=re.I):
            full = urljoin(resp.url, href)
            if MD5 in full or "download" in full.lower() or "/files/" in full.lower():
                found_links.append(full)
        for src in re.findall(r'''src=["']([^"']+)["']''', text, flags=re.I):
            full = urljoin(resp.url, src)
            if MD5 in full or "download" in full.lower() or "/files/" in full.lower():
                found_links.append(full)
    print("== candidate links ==")
    for link in sorted(set(found_links)):
        print(link)


if __name__ == "__main__":
    main()
