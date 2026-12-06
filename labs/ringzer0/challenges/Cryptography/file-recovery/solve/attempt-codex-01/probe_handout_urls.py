#!/usr/bin/env python3
import hashlib
import os
import re
import sys
import urllib.error
import urllib.request

CHAL_ID = "49"
MD5 = "e2c9757d48bd69a357a78223dd4a2bd1"
BASES = [
    f"https://ringzer0ctf.com/challenges/{CHAL_ID}",
    f"https://ringzer0ctf.com/challenges/{CHAL_ID}/download",
    f"https://ringzer0ctf.com/challenges/{CHAL_ID}/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/{CHAL_ID}/download/{MD5}",
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    f"https://ringzer0ctf.com/download/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/download/{MD5}",
    f"https://ringzer0ctf.com/challenges/download/{CHAL_ID}",
]

OUTDIR = os.path.join(os.path.dirname(__file__), "downloads")
os.makedirs(OUTDIR, exist_ok=True)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = r.read()
            return r.status, r.geturl(), dict(r.headers), data
    except urllib.error.HTTPError as e:
        data = e.read()
        return e.code, e.geturl(), dict(e.headers), data
    except Exception as e:
        return "ERR", url, {}, repr(e).encode()


for url in BASES:
    status, final, headers, data = fetch(url)
    ctype = headers.get("Content-Type", "")
    digest = hashlib.md5(data).hexdigest() if data else "-"
    print(f"URL {url}")
    print(f"  status={status} final={final} type={ctype} bytes={len(data)} md5={digest}")
    if b"PK\x03\x04" in data[:64] or digest == MD5:
        path = os.path.join(OUTDIR, os.path.basename(url.rstrip("/")) or f"{CHAL_ID}.bin")
        if not path.endswith(".zip"):
            path += ".zip"
        with open(path, "wb") as f:
            f.write(data)
        print(f"  saved={path}")
    matches = sorted(set(re.findall(rb"https?://[^'\"<>\s]+", data)))[:10]
    if matches:
        for m in matches:
            print("  link", m.decode(errors="replace"))
