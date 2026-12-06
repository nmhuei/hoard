#!/usr/bin/env python3
from pathlib import Path
import re
import urllib.request

OUT = Path(__file__).resolve().parent / "public_writeup_probe"
OUT.mkdir(exist_ok=True)

# Candidate read-only writeup routes observed in local public profile HTML.
URLS = [
    "https://ringzer0ctf.com/challenges/wu/156/?doc=8909",
    "https://ringzer0ctf.com/challenges/wu/156/?doc=9376",
    "https://ringzer0ctf.com/challenges/wu/156?doc=8909",
    "https://ringzer0ctf.com/challenges/wu/156?doc=9376",
]

PATTERNS = [
    re.compile(rb"FLAG[-{][A-Za-z0-9_{}:-]+", re.I),
    re.compile(rb"Steve\s+Jobs", re.I),
    re.compile(rb"answer.{0,80}", re.I | re.S),
]

for idx, url in enumerate(URLS):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-readonly/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
            code = resp.status
            final = resp.geturl()
            ctype = resp.headers.get("content-type", "")
    except Exception as exc:
        print(f"{url} ERROR {exc}")
        continue
    suffix = ".pdf" if data.startswith(b"%PDF") else ".html"
    path = OUT / f"{idx:02d}{suffix}"
    path.write_bytes(data)
    print(f"{url} code={code} final={final} type={ctype} bytes={len(data)} saved={path.name}")
    for pat in PATTERNS:
        hits = [h.decode("utf-8", "replace") for h in pat.findall(data)]
        print(f"  {pat.pattern.decode('ascii', 'replace')}: {hits[:8]}")
