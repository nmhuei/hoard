#!/usr/bin/env python3
import json
import urllib.error
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api/challenges",
    "https://ringzer0ctf.com/api/challenges/109",
    "https://ringzer0ctf.com/api/challenge/109",
]

for url in URLS:
    print(f"=== {url} ===")
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-workspace-readonly-intake", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(500000).decode("utf-8", "replace")
            print(f"status={r.status} type={r.headers.get('Content-Type')} len={len(body)}")
            try:
                data = json.loads(body)
                if isinstance(data, list):
                    for row in data:
                        if str(row.get("id", "")) == "109" or "service password" in str(row).lower():
                            print(json.dumps(row, indent=2)[:4000])
                else:
                    print(json.dumps(data, indent=2)[:4000])
            except Exception:
                print(body[:1000])
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} location={e.headers.get('Location')}")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
