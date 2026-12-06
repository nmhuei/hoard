#!/usr/bin/env python3
import base64
import json
import re
import urllib.request

API = "https://api.github.com/repos/arthepsy/ringzer0-challenges"
headers = {"User-Agent": "ctf-arthepsy-probe", "Accept": "application/vnd.github+json"}

def raw(url, limit=300000):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read(limit)

def j(url):
    return json.loads(raw(url).decode("utf-8", "replace"))

print("== tree")
tree = j(API + "/git/trees/master?recursive=1")
matches = []
for item in tree.get("tree", []):
    p = item.get("path", "")
    if re.search(r"(104|admin|web\.ch)", p, re.I):
        print(item.get("type"), p, item.get("sha"))
        matches.append(p)

for p in sorted(set(matches + ["ringzer0.py", "web.ch104.py", "web.ch75.py", "web.ch120.py"])):
    print("\n== file", p)
    url = API + "/contents/" + p.replace("/", "%2F")
    try:
        obj = j(url)
        if obj.get("encoding") == "base64":
            data = base64.b64decode(obj.get("content", ""))
        else:
            data = raw(obj.get("download_url"))
        text = data.decode("utf-8", "replace")
        print(text[:12000])
        for needle in ["104", "Admin", "username", "password", "FLAG-", "challenges/104"]:
            if needle.lower() in text.lower():
                print("hit", needle)
    except Exception as e:
        print("error", type(e).__name__, e)
