#!/usr/bin/env python3
import re
import urllib.request

URLS = [
    "http://ringzer0team.com/challenges/104",
    "https://ringzer0team.com/challenges/104",
    "http://ringzer0team.com/challenges/104/",
    "https://ringzer0team.com/challenges/104/",
]

for url in URLS:
    print(f"=== {url}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            text = resp.read(5000).decode("utf-8", "replace")
            print(f"status={resp.status} final={resp.geturl()} type={resp.headers.get('content-type')}")
    except Exception as exc:
        print(f"ERROR {type(exc).__name__}: {exc}")
        continue
    plain = re.sub(r"<[^>]+>", " ", text)
    plain = re.sub(r"\\s+", " ", plain)
    print(plain[:1800])
    print("forms?", re.findall(r"<form[^>]*>|<input[^>]*>", text, flags=re.I)[:20])
