#!/usr/bin/env python3
import re
import urllib.error
import urllib.request

URLS = [
    "https://ringzer0ctf.com/challenges/writeups/104",
    "https://ringzer0ctf.com/challenges/104/writeups",
    "https://ringzer0ctf.com/writeups/104",
    "https://ringzer0ctf.com/writeup/492",
    "https://ringzer0ctf.com/writeups/492",
    "https://ringzer0ctf.com/api/writeup/492",
    "https://ringzer0ctf.com/api/writeups/492",
    "https://ringzer0ctf.com/api/challenge/writeup/492",
]

for url in URLS:
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read(3000)
            final = resp.geturl()
            status = resp.status
            ctype = resp.headers.get("content-type")
    except Exception as exc:
        print(f"=== {url}\nERROR {type(exc).__name__}: {exc}")
        continue
    text = data.decode("utf-8", "replace")
    plain = re.sub(r"<[^>]+>", " ", text)
    plain = re.sub(r"\\s+", " ", plain)
    print(f"=== {url}\nstatus={status} final={final} type={ctype} bytes_sample={len(data)}")
    print(plain[:1200])
