#!/usr/bin/env python3
import os
import re
import urllib.error
import urllib.request

URL = "https://ringzer0ctf.com/challenges/42"
nonce = os.environ.get("NONCE", "nonce-local")

cookie = os.environ.get("RINGZERO_COOKIE", "").strip()
parts = []
if cookie:
    parts.append(cookie)
parts.append("flag=1")

req = urllib.request.Request(
    URL,
    headers={
        "User-Agent": f"codex-readonly-ctf/{nonce}",
        "Cookie": "; ".join(parts),
    },
)

try:
    with urllib.request.urlopen(req, timeout=15) as r:
        body = r.read().decode("utf-8", "replace")
        final_url = r.geturl()
        status = r.status
except urllib.error.HTTPError as e:
    body = e.read().decode("utf-8", "replace")
    final_url = e.geturl()
    status = e.code

print(f"nonce={nonce}")
print(f"status={status}")
print(f"final_url={final_url}")
print(f"has_login={'/login' in final_url or 'Login' in body}")

flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", body)))
print("flags=" + repr(flags))

open("challenge42_flag_cookie.body", "w", encoding="utf-8").write(body)
