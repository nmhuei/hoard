#!/usr/bin/env python3
"""Probe RingZer0 lite-mode challenge routes for statement/file leakage."""
from __future__ import annotations

import re
import subprocess


URLS = [
    "https://ringzer0ctf.com/challenges/355?lite=1",
    "https://ringzer0ctf.com/challenges/355/?lite=1",
    "https://ringzer0ctf.com/?lite=1",
    "https://ringzer0ctf.com/challenges?lite=1",
]

for url in URLS:
    proc = subprocess.run(
        ["curl", "-L", "--max-time", "15", "-A", "ctf-readonly-recon/1.0", "-sS", url],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    text = proc.stdout
    print(f"URL {url}")
    print(f"rc={proc.returncode} bytes={len(text)} final-ish")
    title = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    print(f"title={title.group(1).strip() if title else '-'}")
    for needle in ("Reading Through", "c37ae76", "Download", "Login", "FLAG-"):
        m = re.search(needle, text, re.I)
        print(f"{needle}: {'hit' if m else 'miss'}")
        if m:
            snippet = re.sub(r"<[^>]+>", " ", text[max(0, m.start()-400):m.end()+800])
            snippet = re.sub(r"\s+", " ", snippet).strip()
            print(snippet[:1000])
    print("----")
