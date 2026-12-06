#!/usr/bin/env python3
import json
import os
import re
import urllib.request

VID = "5kuzLE2jTgQ"
OUTDIR = "/work/solve/attempt-codex-01/youtube_storyboards"
os.makedirs(OUTDIR, exist_ok=True)

html = urllib.request.urlopen(
    urllib.request.Request(f"https://www.youtube.com/watch?v={VID}", headers={"User-Agent": "Mozilla/5.0"}),
    timeout=25,
).read().decode("utf-8", "replace")

m = re.search(r"var ytInitialPlayerResponse = (\\{.*?\\});", html)
if not m:
    m = re.search(r"ytInitialPlayerResponse\\s*=\\s*(\\{.*?\\});", html)
print("match", bool(m))
if not m:
    raise SystemExit(0)

data = json.loads(m.group(1))
found = []

def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            p = f"{path}.{k}" if path else k
            if "storyboard" in k.lower() or (isinstance(v, str) and "storyboard" in v.lower()):
                found.append((p, v))
            walk(v, p)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, f"{path}[{i}]")

walk(data)
for p, v in found[:30]:
    print("FOUND_PATH", p)
    print(str(v)[:2000])

thumbs = data.get("videoDetails", {}).get("thumbnail", {}).get("thumbnails", [])
print("THUMBS", thumbs)
for i, t in enumerate(thumbs[:5]):
    url = t.get("url")
    if not url:
        continue
    try:
        img = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read()
        path = os.path.join(OUTDIR, f"thumb_{i}.jpg")
        open(path, "wb").write(img)
        print("SAVED_THUMB", path, len(img))
    except Exception as exc:
        print("THUMB_ERROR", type(exc).__name__, exc)
