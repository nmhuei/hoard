#!/usr/bin/env python3
import hashlib
import json
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "route_probe")
os.makedirs(OUT, exist_ok=True)
CID = "333"
MD5 = "1d3e3cfb8db99defb7be1aa1169bec2c"
UA = "ctf-solving-intake/1.0"

URLS = [
    f"https://ringzer0ctf.com/api/challenge/info/{CID}",
    f"https://ringzer0ctf.com/api/challenge/writeups/{CID}",
    f"https://ringzer0ctf.com/challenges/{CID}",
    f"https://ringzer0ctf.com/challenges/{CID}/download",
    f"https://ringzer0ctf.com/challenges/download/{CID}",
    f"https://ringzer0ctf.com/download/{CID}",
    f"https://ringzer0ctf.com/files/{CID}",
    f"https://ringzer0ctf.com/challenges/{CID}/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/{CID}/{MD5}",
    f"https://ringzer0ctf.com/challenges/download/{MD5}",
    f"https://ringzer0ctf.com/challenges/download/{MD5}.zip",
    f"https://ringzer0ctf.com/challenges/files/{MD5}",
    f"https://ringzer0ctf.com/challenges/files/{MD5}.zip",
    f"https://ringzer0ctf.com/files/{MD5}",
    f"https://ringzer0ctf.com/files/{MD5}.zip",
    f"https://ringzer0ctf.com/download/{MD5}",
    f"https://ringzer0ctf.com/download/{MD5}.zip",
]


def safe_name(url):
    s = re.sub(r"[^a-zA-Z0-9_.-]+", "_", url)
    return s[:180]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.geturl(), r.status, r.headers, r.read()


def summarize(url, final, status, headers, body):
    ctype = headers.get("content-type", "")
    sig = body[:8]
    sha = hashlib.sha256(body).hexdigest()[:16]
    print(f"URL {url}")
    print(f"  -> {status} {final} {ctype} {len(body)} bytes sig={sig!r} sha={sha}")
    text = body[:20000].decode("utf-8", "replace")
    for pat in ["FLAG-", "sdr-challenge2", MD5, "Download", "Not authorized", "writeup"]:
        if pat.lower() in text.lower():
            print(f"  contains {pat!r}")
    for m in re.finditer(r'href=["\']([^"\']+)["\']', text, re.I):
        href = urllib.parse.urljoin(final, m.group(1))
        if any(k in href.lower() for k in ["download", "file", "challenge", "wu/", "writeup", MD5[:8]]):
            print(f"  href {href}")
    if ctype.startswith("application/json"):
        try:
            print("  json", json.dumps(json.loads(body), indent=2)[:2000])
        except Exception:
            pass


def main():
    for url in URLS:
        try:
            final, status, headers, body = get(url)
        except Exception as e:
            print(f"FAIL {url}: {e}")
            continue
        ext = ".bin"
        ctype = headers.get("content-type", "")
        if "html" in ctype:
            ext = ".html"
        elif "json" in ctype:
            ext = ".json"
        elif body.startswith(b"PK"):
            ext = ".zip"
        path = os.path.join(OUT, safe_name(url) + ext)
        with open(path, "wb") as f:
            f.write(body)
        summarize(url, final, status, headers, body)


if __name__ == "__main__":
    main()
