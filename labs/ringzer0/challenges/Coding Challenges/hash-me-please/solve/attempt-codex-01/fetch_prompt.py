#!/usr/bin/env python3
import sys
import urllib.request

URL = "http://challenges.ringzer0ctf.com:10013/"

req = urllib.request.Request(URL, headers={"User-Agent": "codex-ringzer0-solver/1.0"})
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        print(f"STATUS {resp.status}")
        print("HEADERS")
        for key, value in resp.headers.items():
            print(f"{key}: {value}")
        print("BODY")
        body = resp.read().decode("utf-8", errors="replace")
        print(body)
except Exception as exc:
    print(f"ERROR {type(exc).__name__}: {exc}", file=sys.stderr)
    raise
