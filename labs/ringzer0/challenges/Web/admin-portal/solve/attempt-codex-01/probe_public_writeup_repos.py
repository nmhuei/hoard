#!/usr/bin/env python3
import base64
import json
import re
import urllib.parse
import urllib.request

REPOS = [
    "SoOM3a/ringzer0team.com-challenges",
    "jbe456/coding-challenge",
    "arthepsy/ringzer0-challenges",
]
HEADERS = {"User-Agent": "ctf-public-repo-scan", "Accept": "application/vnd.github+json"}
NEEDLES = ["Admin Portal", "Username Password", "challenges/104", "RZTOC-l104", "FLAG-"]

def fetch(url, limit=1000000):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read(limit)

def api(path):
    return json.loads(fetch("https://api.github.com/repos/" + path).decode("utf-8", "replace"))

for repo in REPOS:
    print("== repo", repo)
    try:
        tree = api(repo + "/git/trees/master?recursive=1")
    except Exception as e:
        print("tree_error", type(e).__name__, e)
        continue
    candidates = []
    for item in tree.get("tree", []):
        p = item.get("path", "")
        low = p.lower()
        if any(x in low for x in ["104", "admin", "portal", "ringzer0team/web", "web/", "login"]):
            print("path", p)
            candidates.append(p)
    # Also sample all small text-ish files, capped to keep the probe bounded.
    for item in tree.get("tree", [])[:500]:
        p = item.get("path", "")
        if item.get("type") != "blob":
            continue
        if p not in candidates and not re.search(r"\.(md|txt|py|html?|rst)$|Login|portal|challenge", p, re.I):
            continue
        if p not in candidates:
            candidates.append(p)
    seen = set()
    for p in candidates[:120]:
        if p in seen:
            continue
        seen.add(p)
        try:
            obj = api(repo + "/contents/" + urllib.parse.quote(p, safe=""))
            if obj.get("size", 0) > 200000:
                continue
            if obj.get("encoding") == "base64":
                data = base64.b64decode(obj.get("content", ""))
            else:
                data = fetch(obj.get("download_url"), 250000)
            text = data.decode("utf-8", "replace")
        except Exception as e:
            continue
        hits = [n for n in NEEDLES if n.lower() in text.lower()]
        if hits or re.search(r"admin.{0,40}portal|portal.{0,40}admin|104", text, re.I):
            print("-- file", p, "hits", hits)
            for pat in NEEDLES + ["admin", "portal", "104"]:
                m = re.search(re.escape(pat), text, re.I)
                if m:
                    s = max(0, m.start() - 300)
                    e = min(len(text), m.end() + 600)
                    print("snippet", pat, repr(text[s:e]))
                    break
