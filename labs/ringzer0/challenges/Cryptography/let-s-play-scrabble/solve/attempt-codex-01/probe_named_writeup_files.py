#!/usr/bin/env python3
import hashlib
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "named_writeup_file_probe")
os.makedirs(OUT, exist_ok=True)

BASE = "https://ringzer0ctf.com"
DOCS = {
    "10163": "ch300.py",
    "10176": "dysleixa_300.py",
    "10476": "Lets_Play_Scrabble_Towel.pdf",
    "12352": "Writeup-300-Scrabble.pdf",
}

URLS = []
for doc, name in DOCS.items():
    qname = urllib.parse.quote(name)
    URLS.extend([
        f"{BASE}/challenges/wu/300/?doc={doc}&download=1",
        f"{BASE}/challenges/download/wu/{doc}",
        f"{BASE}/challenges/download/wu/{doc}?download=1",
        f"{BASE}/files/writeups/{qname}",
        f"{BASE}/files/writeups/Cryptography-300-{qname}",
        f"{BASE}/writeups/{qname}",
    ])


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 CTF read-only route probe"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.headers.get("content-type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.headers.get("content-type", ""), e.read()
    except Exception as e:
        return "ERR", url, "", str(e).encode()


for i, url in enumerate(URLS):
    status, final, ctype, body = fetch(url)
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", url)
    path = os.path.join(OUT, f"{i:02d}_{safe[:120]}.body")
    with open(path, "wb") as f:
        f.write(body)
    title = ""
    m = re.search(rb"<title>(.*?)</title>", body, flags=re.S | re.I)
    if m:
        title = re.sub(rb"\s+", b" ", m.group(1)).decode("utf-8", errors="replace")
    print(f"[{i:02d}] status={status} bytes={len(body)} sha256={hashlib.sha256(body).hexdigest()[:16]} magic={body[:8]!r} title={title!r} ctype={ctype} final={final}")
