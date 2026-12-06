#!/usr/bin/env python3
import gzip
import json
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "commoncrawl_probe")
TARGETS = [
    "www.radionugget.com/en/blog/onandoff",
    "www.radionugget.com/images/blog/2024/onandoff/onandoff6.webp",
    "www.radionugget.com/images/blog/2024/onandoff/onandoff5.webp",
    "ringzer0ctf.com/download/2e76cce22d72041586086baa6ef09e66*",
    "ringzer0ctf.com/files/2e76cce22d72041586086baa6ef09e66*",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()


def get_indexes():
    body = fetch("https://index.commoncrawl.org/collinfo.json")
    return json.loads(body)


def main():
    os.makedirs(OUT, exist_ok=True)
    indexes = get_indexes()[:6]
    print("INDEXES", [x["id"] for x in indexes])
    for target in TARGETS:
        print("==", target)
        for idx in indexes:
            api = idx["cdx-api"]
            url = api + "?url=" + urllib.parse.quote(target, safe="*") + "&output=json&fl=url,timestamp,status,mime,digest,length,offset,filename&filter=status:200"
            try:
                body = fetch(url)
            except Exception as e:
                print("ERR", idx["id"], repr(e))
                continue
            path = os.path.join(OUT, re.sub(r"[^A-Za-z0-9]+", "_", idx["id"] + "_" + target)[:180] + ".jsonl")
            open(path, "wb").write(body)
            lines = [json.loads(x) for x in body.splitlines()[:5] if x.strip()]
            print(idx["id"], "rows", len(body.splitlines()), "sample", json.dumps(lines[:2])[:1000])


if __name__ == "__main__":
    main()
