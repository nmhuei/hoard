#!/usr/bin/env python3
import hashlib
import urllib.error
import urllib.request

URL = "https://ringzer0ctf.com/challenges/wu/232/?doc=4659"
REFERER = "https://ringzer0ctf.com/profile/5223/Kileak"
OUT = "/work/solve/attempt-codex-01/Pwn232_doc4659.bin"


def main():
    req = urllib.request.Request(
        URL,
        headers={
            "User-Agent": "ctf-public-writeup-fetch/1.0",
            "Referer": REFERER,
            "Accept": "application/pdf,text/html;q=0.9,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read()
            final = resp.geturl()
            ctype = resp.headers.get("content-type", "")
            status = resp.status
    except urllib.error.HTTPError as e:
        body = e.read()
        final = e.geturl()
        ctype = e.headers.get("content-type", "")
        status = e.code
    with open(OUT, "wb") as f:
        f.write(body)
    print(f"status={status} final={final} ctype={ctype} len={len(body)} md5={hashlib.md5(body).hexdigest()} pdf={body.startswith(b'%PDF')}")
    print(body[:300].decode("latin1", "replace").replace("\n", "\\n"))


if __name__ == "__main__":
    main()
