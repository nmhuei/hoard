#!/usr/bin/env python3
from pathlib import Path

import requests

URLS = [
    "https://ringzer0ctf.com/challenges/wu/328/?doc=11958",
    "https://ringzer0ctf.com/challenges/wu/328/?doc=11962",
]
HERE = Path(__file__).resolve().parent
for url in URLS:
    r = requests.get(url, timeout=20)
    name = "public_writeup_" + url.split("doc=")[-1] + ".dat"
    path = HERE / name
    path.write_bytes(r.content)
    print("url", url)
    print("status", r.status_code, "ctype", r.headers.get("content-type"), "len", len(r.content), "path", path)
    print(r.text[:500].replace("\n", "\\n"))
