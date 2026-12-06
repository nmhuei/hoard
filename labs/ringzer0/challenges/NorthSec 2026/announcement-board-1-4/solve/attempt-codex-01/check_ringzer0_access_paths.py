#!/usr/bin/env python3
import json
import urllib.request
import urllib.error

URLS = [
    "https://ringzer0ctf.com/challenges/420",
    "https://ringzer0ctf.com/spawn2pwn",
    "https://ringzer0ctf.com/apidoc",
    "https://ringzer0ctf.com/api",
    "https://ringzer0ctf.com/api/challenges/420",
    "https://ringzer0ctf.com/api/challenge/420",
    "https://ringzer0ctf.com/api/challenges",
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            body = r.read(2048)
            return {
                "url": url,
                "status": r.status,
                "final_url": r.geturl(),
                "content_type": r.headers.get("content-type"),
                "sample": body.decode("utf-8", "replace")[:500],
            }
    except urllib.error.HTTPError as e:
        body = e.read(1024)
        return {
            "url": url,
            "status": e.code,
            "final_url": e.geturl(),
            "content_type": e.headers.get("content-type"),
            "sample": body.decode("utf-8", "replace")[:500],
        }
    except Exception as e:
        return {"url": url, "error": repr(e)}

print(json.dumps([fetch(u) for u in URLS], indent=2))
