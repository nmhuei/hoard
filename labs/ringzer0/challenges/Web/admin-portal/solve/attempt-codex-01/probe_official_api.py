#!/usr/bin/env python3
import json
import re
import sys
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api/challenge/info/104",
    "https://ringzer0ctf.com/api/challenge/writeups/104",
    "https://ringzer0ctf.com/api/challenges/104/writeups",
    "https://ringzer0ctf.com/api/writeups/104",
]

for url in URLS:
    print(f"=== {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
            print(f"status={resp.status} content_type={resp.headers.get('content-type')} bytes={len(data)}")
    except Exception as exc:
        print(f"ERROR {type(exc).__name__}: {exc}")
        continue
    text = data.decode("utf-8", "replace")
    print(text[:4000])
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}@!#$%^&*().,+=:/?<>~`'\"|\\[\\]-]+", text)))
    print(f"FLAGS={flags}")
    try:
        parsed = json.loads(text)
        print("JSON_KEYS=", list(parsed) if isinstance(parsed, dict) else type(parsed).__name__)
    except Exception:
        pass
