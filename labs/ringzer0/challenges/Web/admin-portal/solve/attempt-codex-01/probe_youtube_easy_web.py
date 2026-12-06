#!/usr/bin/env python3
import re
import urllib.parse
import urllib.request

VID = "5kuzLE2jTgQ"
URLS = [
    f"https://www.youtube.com/watch?v={VID}",
    f"https://video.google.com/timedtext?type=list&v={VID}",
    f"https://video.google.com/timedtext?lang=en&v={VID}",
    f"https://www.youtube.com/api/timedtext?lang=en&v={VID}",
]

for url in URLS:
    print(f"=== {url}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            text = resp.read(200000).decode("utf-8", "replace")
            print(f"status={resp.status} final={resp.geturl()} type={resp.headers.get('content-type')} len={len(text)}")
    except Exception as exc:
        print(f"ERROR {type(exc).__name__}: {exc}")
        continue
    for needle in ("Admin Portal", "104", "FLAG-", "username", "password", "RingZer0"):
        idx = text.lower().find(needle.lower())
        print(f"{needle} idx={idx}")
        if idx >= 0:
            print(re.sub(r"\\s+", " ", text[max(0, idx-500):idx+1000])[:1600])
    print("flags", sorted(set(re.findall(r"FLAG-[A-Za-z0-9_-]+", text))))
