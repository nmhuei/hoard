#!/usr/bin/env python3
import hashlib

import requests

BASE = "http://challenges.ringzer0ctf.com:10327/getimage.php"
QS = [
    "75a",
    "75 a",
    "75+a",
    "75%09a",
    "75%0aa",
    "75-1",
    "75_1",
    "75/1",
    "75.0",
    "075",
    "00075",
    " 75",
    "+75",
    "-75",
    "101",
    "999999999999999999999999",
]

for q in QS:
    url = f"{BASE}?id=1&quality={q}"
    r = requests.get(url, timeout=8)
    print(repr(q), "len", len(r.content), "sha", hashlib.sha256(r.content).hexdigest()[:12])
