#!/usr/bin/env python3
import hashlib
import re

import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"

PATHS = [
    "/flag",
    "/flag.txt",
    "/flag.php",
    "/secret",
    "/secret.txt",
    "/admin",
    "/admin.php",
    "/legal",
    "/legal.php",
    "/clinic",
    "/clinic.php",
    "/neurosoft",
    "/images/",
    "/img/",
    "/image/",
    "/uploads/",
    "/photos/",
    "/robots.txt",
    "/server-status",
]

for path in PATHS:
    try:
        r = requests.get(ROOT + path, timeout=8, allow_redirects=False)
        body = re.sub(rb"[^ -~\n\r\t]", b".", r.content[:300]).decode("latin1", "replace").replace("\n", "\\n")
        print(path, r.status_code, r.headers.get("content-type"), len(r.content), hashlib.sha256(r.content).hexdigest()[:12], body)
    except Exception as e:
        print(path, "ERR", type(e).__name__, e)
