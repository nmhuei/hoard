#!/usr/bin/env python3
"""Fetch selected archived profile snapshots and extract nearby challenge/writeup text."""
from __future__ import annotations

import re
import subprocess


SNAPSHOTS = [
    "https://web.archive.org/web/20220705004201id_/https://ringzer0ctf.com/profile/18533/gdenhez",
    "https://web.archive.org/web/20230331130351id_/https://ringzer0ctf.com/profile/18533/gdenhez",
    "https://web.archive.org/web/20220308000000id_/https://ringzer0ctf.com/profile/21514/theindian",
    "https://web.archive.org/web/20221001000000id_/https://ringzer0ctf.com/profile/21514/theindian",
]


for url in SNAPSHOTS:
    print(f"SNAPSHOT {url}")
    proc = subprocess.run(
        ["curl", "-L", "--max-time", "15", "-A", "ctf-readonly-recon/1.0", "-sS", url],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    print(f"RC {proc.returncode} BYTES {len(proc.stdout)} ERR {proc.stderr.strip()}")
    html = proc.stdout
    for needle in (
        "Reading Through the Cloud",
        "Steganography-355-Reading Through the Cloud.pdf",
        "challenges/wu/355",
        "12954",
        "13503",
        "c37ae76",
    ):
        m = re.search(re.escape(needle), html, re.I)
        if not m:
            print(f"MISS {needle}")
            continue
        start = max(0, m.start() - 600)
        end = min(len(html), m.end() + 900)
        snippet = re.sub(r"<[^>]+>", " ", html[start:end])
        snippet = re.sub(r"\s+", " ", snippet).strip()
        print(f"HIT {needle}: {snippet[:1300]}")
    links = sorted(set(re.findall(r'href="([^"]*(?:355|12954|13503)[^"]*)"', html, re.I)))
    print(f"LINKS {links[:20]}")
    print("----")
