#!/usr/bin/env python3
import hashlib
import re

import requests

BASE = "http://challenges.ringzer0ctf.com:10327/getimage.php"

for i in range(0, 81):
    r = requests.get(BASE, params={"id": str(i), "quality": "75"}, timeout=8)
    if r.content:
        comment = re.search(rb"Photo ID [^\xff]+", r.content[:160])
        print(i, "len", len(r.content), "sha", hashlib.sha256(r.content).hexdigest()[:12], "ctype", r.headers.get("content-type"), "comment", comment.group(0).decode("latin1") if comment else "")
