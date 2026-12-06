#!/usr/bin/env python3
import hashlib
import os
import urllib.error
import urllib.request

MD5 = "ca1400d431b68bc7d4dad41642afb47f"
BASES = [
    f"https://ringzer0ctf.com/files/{MD5}",
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/files/{MD5}",
    f"https://ringzer0ctf.com/challenges/files/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/235/{MD5}",
    f"https://ringzer0ctf.com/challenges/235/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/235/download",
    f"https://ringzer0ctf.com/challenges/235/file",
    "https://ringzer0ctf.com/challenges/235",
]

cookie = os.environ.get("RINGZER0_COOKIE") or os.environ.get("PHPSESSID")
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/zip,*/*;q=0.8",
    "Referer": "https://ringzer0ctf.com/challenges/235",
}
if cookie:
    headers["Cookie"] = cookie if "=" in cookie else f"PHPSESSID={cookie}"

for url in BASES:
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = r.read(4096)
            print(url, r.status, r.headers.get("content-type"), r.geturl(), len(data), hashlib.md5(data).hexdigest())
            print(data[:120].replace(b"\n", b"\\n"))
    except urllib.error.HTTPError as e:
        print(url, "HTTP", e.code, e.headers.get("content-type"), e.geturl())
    except Exception as e:
        print(url, type(e).__name__, e)
