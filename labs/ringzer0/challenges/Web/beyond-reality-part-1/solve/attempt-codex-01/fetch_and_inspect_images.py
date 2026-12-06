#!/usr/bin/env python3
import hashlib
import os
import subprocess

import requests

BASE = "http://challenges.ringzer0ctf.com:10327/getimage.php"
OUT = os.path.dirname(__file__)

for i in range(1, 6):
    r = requests.get(BASE, params={"id": str(i), "quality": "100"}, timeout=15)
    path = os.path.join(OUT, f"image{i}_q100.jpg")
    with open(path, "wb") as f:
        f.write(r.content)
    print(path, len(r.content), hashlib.sha256(r.content).hexdigest())

print("## file")
subprocess.run(["file", *[os.path.join(OUT, f"image{i}_q100.jpg") for i in range(1, 6)]], check=False)

print("## strings candidates")
for i in range(1, 6):
    path = os.path.join(OUT, f"image{i}_q100.jpg")
    print("==", os.path.basename(path))
    subprocess.run(["sh", "-c", f"strings {path!r} | grep -Ei 'flag|key|secret|neuro|magick|comment|photo|id|FLAG-' | head -80"], check=False)
