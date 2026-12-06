#!/usr/bin/env python3
import json
import sys
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (compatible; CTF public archive recon)"
INDEXES = ["CC-MAIN-2026-23", "CC-MAIN-2025-51", "CC-MAIN-2024-51", "CC-MAIN-2020-50", "CC-MAIN-2019-47", "CC-MAIN-2019-18"]
PATTERNS = [
    "ringzer0ctf.com/challenges/wu/300*",
    "ringzer0ctf.com/challenges/300*",
    "ringzer0ctf.com/*44479a2a71d33c7db1e676fb39d0ec1a*",
    "ringzer0ctf.com/*ch300.py*",
    "ringzer0ctf.com/*dysleixa_300.py*",
    "ringzer0ctf.com/*Lets_Play_Scrabble_Towel.pdf*",
    "ringzer0ctf.com/*Writeup-300-Scrabble.pdf*",
    "ringzer0ctf.com/*scrabble_solver.py*",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", errors="replace")


def main():
    total = 0
    for idx in INDEXES:
        print(f"## {idx}", flush=True)
        for pat in PATTERNS:
            url = f"https://index.commoncrawl.org/{idx}-index?url={urllib.parse.quote(pat)}&output=json&fl=url,status,mime,digest,timestamp,length"
            try:
                body = fetch(url)
            except Exception as e:
                print(f"ERR {pat}: {e}", flush=True)
                continue
            rows = [json.loads(line) for line in body.splitlines() if line.strip()]
            if rows:
                total += len(rows)
                print(f"PATTERN {pat} rows={len(rows)}", flush=True)
                for row in rows[:10]:
                    print(json.dumps(row, sort_keys=True), flush=True)
    print(f"TOTAL_ROWS={total}", flush=True)


if __name__ == "__main__":
    main()
