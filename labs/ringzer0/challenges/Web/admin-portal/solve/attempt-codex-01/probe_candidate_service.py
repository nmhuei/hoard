#!/usr/bin/env python3
import re
import urllib.error
import urllib.parse
import urllib.request

BASES = [
    "http://challenges.ringzer0ctf.com:10104/",
    "http://challenges.ringzer0team.com:10104/",
    "http://ringzer0team.com:10104/",
]
PATHS = ["", "login", "admin", "robots.txt"]

for base in BASES:
    print(f"### BASE {base}")
    for path in PATHS:
        url = urllib.parse.urljoin(base, path)
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=8) as resp:
                data = resp.read(4096)
                status = resp.status
                final = resp.geturl()
                ctype = resp.headers.get("content-type")
        except Exception as exc:
            print(f"{url} ERROR {type(exc).__name__}: {exc}")
            continue
        text = data.decode("utf-8", "replace")
        print(f"{url} status={status} final={final} type={ctype} bytes_sample={len(data)}")
        print(re.sub(r"\\s+", " ", text[:1000]))
