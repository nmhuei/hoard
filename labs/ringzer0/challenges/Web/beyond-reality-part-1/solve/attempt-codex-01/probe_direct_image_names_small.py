#!/usr/bin/env python3
import hashlib
import re

import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"
PATHS = []
for d in ["/images", "/img", "/assets", ""]:
    for i in range(1, 6):
        for name in [f"{i}.jpg", f"image{i}.jpg", f"photo{i}.jpg"]:
            PATHS.append(f"{d}/{name}")

for p in PATHS:
    try:
        r = requests.get(ROOT + p, timeout=1.5, allow_redirects=False)
    except requests.exceptions.Timeout:
        print(p, "timeout")
        continue
    if r.status_code != 404:
        body = re.sub(rb"[^ -~\n\r\t]", b".", r.content[:180]).decode("latin1", "replace").replace("\n", "\\n")
        print(p, r.status_code, r.headers.get("content-type"), len(r.content), hashlib.sha256(r.content).hexdigest()[:12], body)
