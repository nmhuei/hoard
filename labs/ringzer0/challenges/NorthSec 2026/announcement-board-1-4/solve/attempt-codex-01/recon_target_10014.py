#!/usr/bin/env python3
import json
import re
import urllib.error
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10014"
PATHS = ["/", "/robots.txt", "/login", "/admin", "/api", "/api/announcements", "/announcements", "/board", "/static/", "/assets/"]

def fetch(path, method="GET", data=None):
    url = urllib.parse.urljoin(BASE, path)
    body = None
    headers = {"User-Agent": "codex-ctf-recon/1.0"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            raw = r.read(20000)
            text = raw.decode("utf-8", "replace")
            return {
                "path": path,
                "status": r.status,
                "final_url": r.geturl(),
                "headers": dict(r.headers),
                "title": (re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S) or [None, ""])[1].strip(),
                "forms": re.findall(r"<form\b.*?</form>", text, re.I | re.S)[:5],
                "links": sorted(set(re.findall(r'''(?:href|src)=["']([^"']+)''', text, re.I)))[:80],
                "flags": sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}-]+", text))),
                "sample": text[:1200],
            }
    except urllib.error.HTTPError as e:
        raw = e.read(5000)
        return {"path": path, "status": e.code, "final_url": e.geturl(), "headers": dict(e.headers), "sample": raw.decode("utf-8", "replace")[:1200]}
    except Exception as e:
        return {"path": path, "error": repr(e)}

print(json.dumps([fetch(p) for p in PATHS], indent=2))
