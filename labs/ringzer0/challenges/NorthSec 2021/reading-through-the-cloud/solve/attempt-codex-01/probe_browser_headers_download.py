#!/usr/bin/env python3
"""Try the intended /files/<md5>.zip endpoint with ordinary browser-like headers."""
from __future__ import annotations

import hashlib
import pathlib
import subprocess


OUT = pathlib.Path("solve/attempt-codex-01/browser_header_download")
OUT.mkdir(exist_ok=True)

url = "https://ringzer0ctf.com/files/c37ae76a4680ae603133e403db58f082.zip"
headers = [
    "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,application/zip,*/*;q=0.8",
    "Accept-Language: en-US,en;q=0.9",
    "Referer: https://ringzer0ctf.com/challenges/355",
    "Upgrade-Insecure-Requests: 1",
]
cmd = [
    "curl",
    "-L",
    "--max-time",
    "20",
    "-A",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
]
for h in headers:
    cmd += ["-H", h]
cmd += ["-D", str(OUT / "headers.txt"), "-o", str(OUT / "body.bin"), url]
proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
body = (OUT / "body.bin").read_bytes() if (OUT / "body.bin").exists() else b""
print(f"rc={proc.returncode} bytes={len(body)} sha256={hashlib.sha256(body).hexdigest() if body else '-'}")
print(f"stderr={proc.stderr.strip()}")
print(f"magic={body[:8]!r}")
print(body[:500].decode(errors="replace"))
