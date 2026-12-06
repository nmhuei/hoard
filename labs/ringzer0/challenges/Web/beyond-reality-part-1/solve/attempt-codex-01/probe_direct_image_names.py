#!/usr/bin/env python3
import hashlib
import re

import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"
PATHS = []
for d in ["", "/images", "/image", "/img", "/photos", "/assets", "/static"]:
    for i in range(1, 6):
        for ext in ["jpg", "jpeg", "png"]:
            PATHS.append(f"{d}/{i}.{ext}")
            PATHS.append(f"{d}/image{i}.{ext}")
            PATHS.append(f"{d}/photo{i}.{ext}")

seen = set()
for p in PATHS:
    if p in seen:
        continue
    seen.add(p)
    r = requests.get(ROOT + p, timeout=8, allow_redirects=False)
    if r.status_code != 404:
        body = re.sub(rb"[^ -~\n\r\t]", b".", r.content[:180]).decode("latin1", "replace").replace("\n", "\\n")
        print(p, r.status_code, r.headers.get("content-type"), len(r.content), hashlib.sha256(r.content).hexdigest()[:12], body)
