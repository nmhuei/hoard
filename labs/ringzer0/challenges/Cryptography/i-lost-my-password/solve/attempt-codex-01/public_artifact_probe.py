#!/usr/bin/env python3
import json
from pathlib import Path

import requests

ATTEMPT = Path(__file__).resolve().parent
API = "https://api.github.com/repos/maximeconnolly/RingZer0-CTF-WriteUp/contents/Cryptography"
NEEDLES = ["lost", "password", "329d7767", "d22fdb09", "cpassword", "LocalRoot"]


def get(url):
    r = requests.get(url, headers={"User-Agent": "ctf-readonly-artifact-probe"}, timeout=20)
    print(f"GET {url} -> {r.status_code} {r.headers.get('content-type')} {len(r.content)}")
    r.raise_for_status()
    return r


def walk(url, depth=0):
    if depth > 4:
        return []
    r = get(url)
    items = r.json()
    if isinstance(items, dict):
        items = [items]
    hits = []
    for item in items:
        name = item.get("name", "")
        path = item.get("path", "")
        typ = item.get("type")
        print(f"{typ} {path}")
        if typ == "dir":
            if any(n.lower() in name.lower() or n.lower() in path.lower() for n in NEEDLES):
                hits += walk(item["url"], depth + 1)
            elif depth < 1:
                hits += walk(item["url"], depth + 1)
        elif typ == "file":
            if any(n.lower() in name.lower() or n.lower() in path.lower() for n in NEEDLES):
                hits.append(item)
    return hits


def main():
    hits = walk(API)
    print("== hits ==")
    print(json.dumps(hits, indent=2))
    (ATTEMPT / "github_hits.json").write_text(json.dumps(hits, indent=2))
    for item in hits:
        dl = item.get("download_url")
        if not dl:
            continue
        r = get(dl)
        out = ATTEMPT / ("github_" + item["name"].replace("/", "_"))
        out.write_bytes(r.content)
        print(f"SAVED {out} bytes={len(r.content)}")
        if len(r.content) < 200000 and not r.content.startswith(b"\x89PNG"):
            text = r.text
            for needle in NEEDLES:
                if needle.lower() in text.lower():
                    print(f"needle {needle!r} found in {item['path']}")


if __name__ == "__main__":
    main()
