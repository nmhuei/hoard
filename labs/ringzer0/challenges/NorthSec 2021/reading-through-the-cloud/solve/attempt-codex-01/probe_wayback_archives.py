#!/usr/bin/env python3
"""Check Internet Archive CDX for archived challenge, handout, and writeup routes."""
from __future__ import annotations

import json
import urllib.parse
import urllib.request


TARGETS = [
    "https://ringzer0ctf.com/challenges/355",
    "https://ringzer0ctf.com/challenges/wu/355/?doc=12954",
    "https://ringzer0ctf.com/challenges/wu/355/?doc=13503",
    "https://ringzer0ctf.com/files/c37ae76a4680ae603133e403db58f082.zip",
    "https://ringzer0ctf.com/profile/21514/theindian",
    "https://ringzer0ctf.com/profile/18533/gdenhez",
]


def cdx(url: str) -> list[list[str]]:
    query = urllib.parse.urlencode(
        {
            "url": url,
            "output": "json",
            "fl": "timestamp,original,statuscode,mimetype,digest,length",
            "filter": "statuscode:200",
            "collapse": "digest",
        }
    )
    api = f"https://web.archive.org/cdx?{query}"
    req = urllib.request.Request(api, headers={"User-Agent": "ctf-readonly-recon/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        body = r.read().decode(errors="replace")
    if not body.strip():
        return []
    data = json.loads(body)
    return data[1:] if data and data[0] and data[0][0] == "timestamp" else data


for target in TARGETS:
    print(f"TARGET {target}")
    try:
        rows = cdx(target)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR {exc}")
        print("----")
        continue
    print(f"ROWS {len(rows)}")
    for row in rows[:10]:
        ts, original, status, mimetype, digest, length = row
        replay = f"https://web.archive.org/web/{ts}id_/{original}"
        print(f"{ts} {status} {mimetype} len={length} digest={digest} {replay}")
    print("----")
