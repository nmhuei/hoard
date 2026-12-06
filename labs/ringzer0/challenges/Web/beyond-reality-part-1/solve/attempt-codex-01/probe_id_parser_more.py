#!/usr/bin/env python3
import hashlib
import re

import requests

BASE = "http://challenges.ringzer0ctf.com:10327/getimage.php"
IDS = [
    "1 a",
    "1+a",
    "1%09a",
    "1%0aa",
    "1.0",
    "1-1",
    "1_1",
    "1/1",
    "1..",
    "1%2e%2e",
    "1%252e%252e",
    "1%20-set%20comment%20CODEX",
]

for idv in IDS:
    url = f"{BASE}?id={idv}&quality=75"
    r = requests.get(url, timeout=8)
    comment = re.search(rb"Photo ID [^\xff]+", r.content[:160])
    print(repr(idv), "len", len(r.content), "sha", hashlib.sha256(r.content).hexdigest()[:12], "comment", comment.group(0).decode("latin1") if comment else "")
