#!/usr/bin/env python3
from pathlib import Path
import re
import urllib.request

OUT = Path(__file__).resolve().parent / "challenge_page_probe"
OUT.mkdir(exist_ok=True)
URLS = [
    "https://ringzer0ctf.com/challenges/156",
    "https://ringzer0ctf.com/challenges/156/",
]

for idx, url in enumerate(URLS):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-readonly/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
            final = resp.geturl()
            code = resp.status
            headers = dict(resp.headers)
    except Exception as exc:
        print(f"{url}: ERROR {exc}")
        continue
    target = OUT / f"{idx:02d}.html"
    target.write_bytes(data)
    text = data.decode("utf-8", "replace")
    print(f"{url}: code={code} final={final} bytes={len(data)} saved={target}")
    for pat in [r"FLAG-[A-Za-z0-9_-]+", r"name=[\"'][^\"']+", r"action=[\"'][^\"']+", r"csrf|token|answer|flag"]:
        hits = re.findall(pat, text, re.I)
        print(f"  {pat}: {hits[:10]}")
