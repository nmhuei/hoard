#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request

API = "https://api.github.com/repos/garigouster/CTF"
headers = {"User-Agent": "ctf-github-history", "Accept": "application/vnd.github+json"}

def fetch(url):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

paths = [
    "RingZer0 Team/Web/RZTOC-l104.zip",
    "RingZer0 Team/Web/RZTOC-l104.pdf",
    "RingZer0 Team/Web/RZTOC-l104.tar",
    "RingZer0 Team/Web/",
]

for path in paths:
    url = API + "/commits?path=" + urllib.parse.quote(path, safe="") + "&per_page=20"
    print("== commits", path)
    try:
        commits = fetch(url)
    except Exception as e:
        print("error", type(e).__name__, e)
        continue
    print("count", len(commits) if isinstance(commits, list) else commits)
    for c in commits[:10]:
        sha = c.get("sha")
        print("commit", sha, c.get("commit", {}).get("committer", {}).get("date"), c.get("commit", {}).get("message", "").splitlines()[0])
        try:
            detail = fetch(API + "/commits/" + sha)
            for f in detail.get("files", []):
                fn = f.get("filename", "")
                if "l104" in fn.lower() or "Admin Portal" in detail.get("commit", {}).get("message", "") or "/Web/" in fn:
                    print(" file", f.get("status"), f.get("filename"), "raw", f.get("raw_url"), "patch?", bool(f.get("patch")))
        except Exception as e:
            print(" detail_error", type(e).__name__, e)

print("== current tree Web l104 neighbors")
try:
    tree = fetch(API + "/git/trees/master?recursive=1")
    for item in tree.get("tree", []):
        path = item.get("path", "")
        if "RingZer0 Team/Web/" in path and ("l104" in path.lower() or "104" in path or "Admin" in path):
            print(item.get("type"), path, item.get("sha"), item.get("url"))
except Exception as e:
    print("tree_error", type(e).__name__, e)
