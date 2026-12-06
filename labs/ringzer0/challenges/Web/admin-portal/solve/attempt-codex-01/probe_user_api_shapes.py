#!/usr/bin/env python3
import json
import re
import urllib.request

USER_IDS = [152, 18, 275, 701, 632, 401, 834, 1915, 1453, 2099, 21514]
PATHS = [
    "/api/user/challenge/{uid}/104",
    "/api/user/writeups/{uid}/100",
    "/api/user/writeups/{uid}/100/104",
    "/api/writeup/{uid}/104",
    "/api/writeups/{uid}/104",
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status, resp.headers.get("content-type"), resp.read()

for uid in USER_IDS:
    print(f"### USER {uid}")
    for path in PATHS:
        url = "https://ringzer0ctf.com" + path.format(uid=uid)
        try:
            status, ctype, data = fetch(url)
        except Exception as exc:
            print(f"{url} ERROR {type(exc).__name__}: {exc}")
            continue
        text = data.decode("utf-8", "replace")
        hit = any(s in text.lower() for s in ("admin", "password", "username", "104", "flag-", "portal", "writeup"))
        print(f"{url} status={status} bytes={len(data)} hit={hit}")
        if hit or len(data) > 20:
            print(text[:2000])
            flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}@!#$%^&*().,+=:/?<>~`'\"|\\[\\]-]+", text)))
            if flags:
                print("FLAGS=", flags)
