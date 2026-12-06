#!/usr/bin/env python3
"""Try direct Wayback replay URLs for the archived writeup link."""
from __future__ import annotations

import hashlib
import pathlib
import re
import subprocess


OUT = pathlib.Path("solve/attempt-codex-01/archived_writeup_fetch")
OUT.mkdir(exist_ok=True)

URLS = [
    "https://web.archive.org/web/20221001000000id_/https://ringzer0ctf.com/challenges/wu/355/?doc=12954",
    "https://web.archive.org/web/20221001000000/https://ringzer0ctf.com/challenges/wu/355/?doc=12954",
    "https://web.archive.org/web/20230331130351id_/https://ringzer0ctf.com/challenges/wu/355/?doc=13503",
    "https://web.archive.org/web/20230331130351/https://ringzer0ctf.com/challenges/wu/355/?doc=13503",
]


for idx, url in enumerate(URLS, 1):
    dest = OUT / f"{idx:02d}.body"
    print(f"FETCH {idx} {url}")
    proc = subprocess.run(
        ["curl", "-L", "--max-time", "20", "-A", "ctf-readonly-recon/1.0", "-sS", "-D", str(OUT / f"{idx:02d}.headers"), "-o", str(dest), url],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    data = dest.read_bytes() if dest.exists() else b""
    print(f"RC {proc.returncode} BYTES {len(data)} SHA256 {hashlib.sha256(data).hexdigest() if data else '-'} ERR {proc.stderr.strip()}")
    print(data[:16])
    text = data[:5000].decode(errors="replace")
    title = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    print(f"TITLE {title.group(1).strip() if title else '-'}")
    for needle in ("Reading Through", "FLAG-", "password", "zsteg", "exif", "cloud", "pdf"):
        m = re.search(needle, text, re.I)
        print(f"{needle}: {'hit' if m else 'miss'}")
    print("----")
