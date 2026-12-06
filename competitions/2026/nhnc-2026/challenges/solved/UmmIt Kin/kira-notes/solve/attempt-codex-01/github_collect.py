#!/usr/bin/env python3
import base64
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://api.github.com/repos/UmmItKin/Kira-Notes"
OUT = Path(__file__).resolve().parent / "github_dump"
OUT.mkdir(exist_ok=True)

def get(url, accept="application/vnd.github+json"):
    req = urllib.request.Request(url, headers={
        "Accept": accept,
        "User-Agent": "ctf-kira-notes-analysis",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = resp.read()
        print(resp.status, url, len(data))
        return data, dict(resp.headers)

def save_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, sort_keys=True), encoding="utf-8")

def api_json(path_or_url):
    url = path_or_url if path_or_url.startswith("http") else BASE + path_or_url
    data, _ = get(url)
    return json.loads(data)

repo = api_json("")
save_json("repo.json", repo)

commits = api_json("/commits?per_page=100")
save_json("commits.json", commits)
for c in commits:
    sha = c["sha"]
    detail = api_json(f"/commits/{sha}")
    save_json(f"commit_{sha}.json", detail)
    time.sleep(0.1)

tree = api_json(f"/git/trees/{repo['default_branch']}?recursive=1")
save_json("tree.json", tree)

for ent in tree.get("tree", []):
    if ent.get("type") != "blob":
        continue
    path = ent["path"]
    size = ent.get("size", 0) or 0
    if size > 500_000:
        print("skip large", path, size)
        continue
    raw_url = f"https://raw.githubusercontent.com/UmmItKin/Kira-Notes/{repo['default_branch']}/{path}"
    try:
        data, _ = get(raw_url, accept="*/*")
    except urllib.error.HTTPError as exc:
        print("raw error", exc.code, path)
        continue
    target = OUT / "raw" / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    time.sleep(0.1)

print("=== grep ===")
pat = re.compile(rb"NHNC\{[^}]*\}|flag|nhnc|kira|note|secret|password|proton|slmails|countdown|death|guest|download", re.I)
for p in sorted(OUT.rglob("*")):
    if not p.is_file():
        continue
    data = p.read_bytes()
    for m in pat.finditer(data):
        start = max(0, m.start() - 120)
        end = min(len(data), m.end() + 220)
        ctx = data[start:end].replace(b"\n", b" ")
        print(f"{p.relative_to(OUT)}:{m.start()}: {ctx[:700].decode('utf-8', 'replace')}")
