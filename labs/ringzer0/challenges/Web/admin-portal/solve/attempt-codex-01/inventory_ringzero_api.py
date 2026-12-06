#!/usr/bin/env python3
import json
import re
import urllib.parse
import urllib.request

BASE = "https://ringzer0ctf.com"

paths = [
    "/api",
    "/api/",
    "/api/challenge",
    "/api/challenge/",
    "/api/challenge/info/104",
    "/api/challenge/104",
    "/api/challenge/get/104",
    "/api/challenge/view/104",
    "/api/challenges/104",
    "/api/challenges/info/104",
    "/api/challenges",
    "/api/web/challenge/104",
    "/api/web/104",
    "/api/ctf/challenge/104",
    "/api/ctf/challenges/104",
    "/api/challenge/104/info",
    "/api/challenge/104/description",
    "/api/challenge/104/source",
    "/api/challenge/104/url",
    "/api/challenge/104/link",
    "/api/challenge/104/attachments",
    "/api/challenge/104/files",
    "/api/challenge/104/download",
    "/api/challenge/104/launch",
    "/api/challenge/104/start",
]

def fetch(path):
    url = BASE + path
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 ctf-api-inventory",
        "Accept": "application/json,text/html,*/*",
    })
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = r.read(200000)
            return r.status, r.geturl(), r.headers.get("content-type", ""), data
    except Exception as e:
        return "ERR", url, type(e).__name__, str(e).encode()

print("## API path probes")
for p in paths:
    status, final, ctype, data = fetch(p)
    text = data.decode("utf-8", "replace")
    interesting = []
    for needle in ["Admin Portal", "Username", "Password", "FLAG-", "challenge", "url", "login"]:
        if needle.lower() in text.lower():
            interesting.append(needle)
    print("PATH", p, "status", status, "final", final, "ctype", ctype, "len", len(data), "hits", ",".join(interesting))
    if "Admin Portal" in text or "Username" in text or "Password" in text:
        print(text[:2000].replace("\n", "\\n"))

print("\n## Homepage/static route mining")
for p in ["/", "/challenges", "/api/challenge/info/104"]:
    status, final, ctype, data = fetch(p)
    text = data.decode("utf-8", "replace")
    routes = sorted(set(re.findall(r"['\"](/api/[^'\"<> ]+)", text)))
    js = sorted(set(re.findall(r"['\"]([^'\"]+\\.js(?:\\?[^'\"]*)?)", text)))
    print("PAGE", p, "status", status, "routes", len(routes), "js", len(js))
    for r in routes[:50]:
        print(" route", r)
    for j in js[:30]:
        print(" js", urllib.parse.urljoin(BASE, j))
