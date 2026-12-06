#!/usr/bin/env python3
import urllib.request

URL = "http://chal4.teagod.tech:6767/"
OUT = "solve/attempt-codex-01/index.html"

req = urllib.request.Request(URL, headers={"User-Agent": "codex-ctf-recon/1.0"})
with urllib.request.urlopen(req, timeout=15) as r:
    body = r.read()
with open(OUT, "wb") as f:
    f.write(body)
print(f"saved {len(body)} bytes to {OUT}")
