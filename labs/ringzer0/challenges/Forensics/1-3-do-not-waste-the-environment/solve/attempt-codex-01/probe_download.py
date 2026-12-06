#!/usr/bin/env python3
import hashlib
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://ringzer0ctf.com"
MD5 = "b64021d477b2505fcb37e6b46701bb5a"
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "handout", f"{MD5}.zip"))
UA = "ctf-suite-readonly-intake/1.0"

paths = [
    f"/challenges/download/{MD5}",
    f"/challenges/download/{MD5}.zip",
    f"/files/{MD5}.zip",
    f"/static/uploads/{MD5}.zip",
    f"/uploads/{MD5}.zip",
    f"/challenges/86",
]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read()
            return r.status, r.geturl(), r.headers.get("content-type", ""), body
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.headers.get("content-type", ""), e.read()
    except Exception as e:
        return "ERR", url, type(e).__name__, str(e).encode()

os.makedirs(os.path.dirname(OUT), exist_ok=True)
for path in paths:
    url = urllib.parse.urljoin(BASE, path)
    status, final, ctype, body = get(url)
    print(f"URL {url} -> status={status} final={final} ctype={ctype} bytes={len(body)}")
    if body[:4] == b"PK\x03\x04":
        got = hashlib.md5(body).hexdigest()
        print(f"ZIP md5={got}")
        if got == MD5:
            with open(OUT, "wb") as f:
                f.write(body)
            print(f"SAVED {OUT}")
            sys.exit(0)
    if isinstance(status, int) and status == 200 and b"Download" in body[:200000]:
        for m in re.finditer(rb'href=["\']([^"\']+)["\']', body):
            href = m.group(1).decode(errors="replace")
            if MD5 in href or "download" in href.lower():
                print(f"LINK {href}")

print("NO_ZIP")
sys.exit(1)
