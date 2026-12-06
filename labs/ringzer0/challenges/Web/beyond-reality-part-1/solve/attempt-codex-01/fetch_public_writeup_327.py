#!/usr/bin/env python3
from pathlib import Path

import requests

URL = "https://ringzer0ctf.com/challenges/wu/327/?doc=11955"
HERE = Path(__file__).resolve().parent
out = HERE / "public_writeup_327_doc11955.pdf"
r = requests.get(URL, timeout=20)
out.write_bytes(r.content)
print("status", r.status_code)
print("content-type", r.headers.get("content-type"))
print("length", len(r.content))
print("path", out)
print("prefix", r.content[:80])
