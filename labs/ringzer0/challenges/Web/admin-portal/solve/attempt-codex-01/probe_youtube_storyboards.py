#!/usr/bin/env python3
import json
import os
import re
import urllib.parse
import urllib.request

VID = "5kuzLE2jTgQ"
OUTDIR = "/work/solve/attempt-codex-01/youtube_storyboards"
os.makedirs(OUTDIR, exist_ok=True)

req = urllib.request.Request(f"https://www.youtube.com/watch?v={VID}", headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
print("html_len", len(html))
for key in ("storyboardSpec", "playerStoryboardSpecRenderer", "thumbnail", "Admin Portal", "FLAG-"):
    idx = html.find(key)
    print("key", key, "idx", idx)
    if idx >= 0:
        print(html[max(0, idx - 300): idx + 500])

m = re.search(r'"storyboardSpec":"([^"]+)"', html)
if not m:
    print("NO_STORYBOARD_SPEC")
    raise SystemExit(0)

spec = m.group(1).encode("utf-8").decode("unicode_escape")
print("SPEC", spec[:1000])
parts = spec.split("|")
base = parts[0]
print("PARTS", len(parts))
for i, part in enumerate(parts[1:4], 1):
    fields = part.split("#")
    if len(fields) < 8:
        print("bad part", i, part[:200])
        continue
    # Conservative fetch of the first storyboard tile for each listed level.
    url = base.replace("$L", str(i - 1)).replace("$N", fields[6].split("$")[0]).replace("$M", "0")
    print("FETCH", i, url)
    try:
        img = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=25).read()
    except Exception as exc:
        print("FETCH_ERROR", type(exc).__name__, exc)
        continue
    path = os.path.join(OUTDIR, f"storyboard_{i}.jpg")
    open(path, "wb").write(img)
    print("SAVED", path, len(img), img[:8])
