#!/usr/bin/env python3
"""Bounded Wayback CDX probe using curl max-time to avoid hanging."""
from __future__ import annotations

import json
import subprocess
import urllib.parse


TARGETS = [
    "https://ringzer0ctf.com/challenges/355",
    "https://ringzer0ctf.com/challenges/wu/355/?doc=12954",
    "https://ringzer0ctf.com/challenges/wu/355/?doc=13503",
    "https://ringzer0ctf.com/files/c37ae76a4680ae603133e403db58f082.zip",
    "https://ringzer0ctf.com/profile/21514/theindian",
    "https://ringzer0ctf.com/profile/18533/gdenhez",
]


for target in TARGETS:
    query = urllib.parse.urlencode(
        {
            "url": target,
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest,length",
            "filter": "statuscode:200",
            "collapse": "digest",
        }
    )
    api = f"https://web.archive.org/cdx?{query}"
    print(f"TARGET {target}")
    proc = subprocess.run(
        ["curl", "-L", "--max-time", "8", "-A", "ctf-readonly-recon/1.0", "-sS", api],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode != 0:
        print(f"ERROR curl rc={proc.returncode} stderr={proc.stderr.strip()}")
        print("----")
        continue
    body = proc.stdout.strip()
    if not body:
        print("ROWS 0")
        print("----")
        continue
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        print(f"NONJSON {body[:300]}")
        print("----")
        continue
    rows = data[1:] if data and data[0] and data[0][0] == "timestamp" else data
    print(f"ROWS {len(rows)}")
    for row in rows[:10]:
        ts, original, status, mimetype, digest, length = row
        print(f"{ts} {status} {mimetype} len={length} digest={digest} https://web.archive.org/web/{ts}id_/{original}")
    print("----")
