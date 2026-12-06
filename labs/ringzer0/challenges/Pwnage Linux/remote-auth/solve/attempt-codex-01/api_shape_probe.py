#!/usr/bin/env python3
import json
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api",
    "https://ringzer0ctf.com/api/",
    "https://ringzer0ctf.com/api/challenge",
    "https://ringzer0ctf.com/api/challenges",
    "https://ringzer0ctf.com/api/list",
    "https://ringzer0ctf.com/api/categories",
]

for url in URLS:
    print(f"=== {url} ===")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            body = r.read(200000)
        print(body[:1000].decode("utf-8", "replace"))
        try:
            data = json.loads(body)
            stack = [data]
            hits = []
            while stack:
                x = stack.pop()
                if isinstance(x, dict):
                    if x.get("id") == 181 or x.get("title") == "Remote Auth":
                        hits.append(x)
                    stack.extend(x.values())
                elif isinstance(x, list):
                    stack.extend(x)
            print("hits:", json.dumps(hits[:5], indent=2))
        except Exception as exc:
            print("json_error:", repr(exc))
    except Exception as exc:
        print("error:", repr(exc))
