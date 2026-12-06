#!/usr/bin/env python3
import json
import os
import re
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "writeup_metadata")
URLS = [
    "https://ringzer0ctf.com/api/challenge/writeups/332",
    "https://ringzer0ctf.com/api/challenge/info/332",
    "https://ringzer0ctf.com/api/challenge/users/332/50",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for url in URLS:
        body = fetch(url)
        print("==", url)
        print(body.decode("utf-8", "replace")[:5000])
        with open(os.path.join(OUT, re.sub(r"[^A-Za-z0-9]+", "_", url) + ".json"), "wb") as f:
            f.write(body)
        try:
            obj = json.loads(body)
            print(json.dumps(obj, indent=2)[:5000])
        except Exception:
            pass


if __name__ == "__main__":
    main()
