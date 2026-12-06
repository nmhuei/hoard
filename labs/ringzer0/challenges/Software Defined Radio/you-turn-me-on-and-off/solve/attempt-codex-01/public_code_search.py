#!/usr/bin/env python3
import json
import os
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "public_code_search")
QUERIES = [
    "2e76cce22d72041586086baa6ef09e66",
    "sdr-challenge1.cfile",
    "\"You Turn Me On And Off\" RingZer0",
    "\"SDR-332-You Turn Me On and Off.pdf\"",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for q in QUERIES:
        url = "https://api.github.com/search/code?q=" + urllib.parse.quote(q)
        print("==", q)
        try:
            body = fetch(url)
        except Exception as e:
            print("ERR", repr(e))
            continue
        print(body[:3000].decode("utf-8", "replace"))
        open(os.path.join(OUT, urllib.parse.quote(q, safe="") + ".json"), "wb").write(body)


if __name__ == "__main__":
    main()
