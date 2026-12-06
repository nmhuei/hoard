#!/usr/bin/env python3
import re
import urllib.parse
import urllib.request

BASE = "https://ringzer0ctf.com"
PATHS = ["/api", "/api/docs", "/apidoc", "/api/doc", "/api/documentation", "/tool", "/spawn2pwn"]


def fetch(path):
    url = urllib.parse.urljoin(BASE, path)
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, r.geturl(), body
    except Exception as e:
        return None, url, repr(e)


seen = set()
for path in PATHS:
    status, url, body = fetch(path)
    print(f"=== {path} status={status} final={url} bytes={len(body)}")
    print(re.sub(r"\s+", " ", body[:1000]))
    for href in re.findall(r'href=["\']([^"\']+)["\']', body, flags=re.I):
        full = urllib.parse.urljoin(url, href)
        if "ringzer0ctf.com" in full and ("/api" in full or "spawn" in full.lower()):
            seen.add(full)

print("=== candidate links")
for link in sorted(seen):
    print(link)
