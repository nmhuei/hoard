#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request

QUERIES = [
    '"RZTOC-l104.zip"',
    '"RZTOC-l104"',
    '"Admin Portal" "RingZer0"',
    '"challenges/104" "Admin Portal"',
    '"Username Password" "RingZer0"',
]

for q in QUERIES:
    url = "https://api.github.com/search/code?q=" + urllib.parse.quote(q)
    print("===", q)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0", "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            text = resp.read().decode("utf-8", "replace")
            print("status", resp.status, "remaining", resp.headers.get("x-ratelimit-remaining"))
    except Exception as exc:
        print("ERROR", type(exc).__name__, exc)
        continue
    data = json.loads(text)
    print("total_count", data.get("total_count"))
    for item in data.get("items", [])[:10]:
        print(item.get("html_url"), item.get("repository", {}).get("full_name"))
