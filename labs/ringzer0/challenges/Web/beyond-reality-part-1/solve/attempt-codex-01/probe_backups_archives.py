#!/usr/bin/env python3
import hashlib
import re

import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"
NAMES = [
    "/getimage.php.save",
    "/getimage.php.swp",
    "/.getimage.php.swp",
    "/getimage.php.txt",
    "/getimage.php.old",
    "/getimage.php.orig",
    "/getimage.php~",
    "/index.php.save",
    "/index.php.swp",
    "/.index.php.swp",
    "/index.php.txt",
    "/index.php.old",
    "/index.php.orig",
    "/backup.zip",
    "/backup.tar.gz",
    "/source.zip",
    "/src.zip",
    "/www.zip",
    "/app.zip",
]

for p in NAMES:
    r = requests.get(ROOT + p, timeout=8, allow_redirects=False)
    if r.status_code != 404 or len(r.content) != 291:
        text = re.sub(rb"[^ -~\n\r\t]", b".", r.content[:240]).decode("latin1", "replace").replace("\n", "\\n")
        print(p, r.status_code, r.headers.get("content-type"), len(r.content), hashlib.sha256(r.content).hexdigest()[:12], text)
    else:
        print(p, "404")
