#!/usr/bin/env python3
import json
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "indexed_artifact_search")
QUERIES = [
    "2e76cce22d72041586086baa6ef09e66",
    "sdr-challenge1.cfile",
    "\"You Turn Me On And Off\" \"RingZer0\"",
    "\"You Turn Me On And Off\" \"sdr-challenge1\"",
    "\"Don't flip out, Thomas\" \"Trustwave CTF 2020\"",
]


def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json,text/html;q=0.9,*/*;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save(name, body):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(body)
    return path


def main():
    for q in QUERIES:
        print("== QUERY", q)
        urls = [
            "https://grep.app/api/search?q=" + urllib.parse.quote(q),
            "https://gitlab.com/search?scope=blobs&search=" + urllib.parse.quote(q),
            "https://github.com/search?type=code&q=" + urllib.parse.quote(q),
        ]
        for url in urls:
            key = re.sub(r"[^A-Za-z0-9]+", "_", url)[:180]
            try:
                final, ctype, body = fetch(url)
            except Exception as e:
                print("ERR", url, repr(e))
                continue
            path = save(key + ".body", body)
            print("URL", final, "TYPE", ctype, "LEN", len(body), "PATH", path)
            text = body.decode("utf-8", "replace")
            if "grep.app/api" in url:
                try:
                    print(json.dumps(json.loads(text), indent=2)[:4000])
                except Exception:
                    print(text[:1000])
            else:
                hits = []
                for needle in ["2e76", "sdr-challenge1", "You Turn Me", "Trustwave", "onandoff"]:
                    idx = text.lower().find(needle.lower())
                    if idx >= 0:
                        hits.append(text[max(0, idx - 250):idx + 500])
                print("\n---SNIP---\n".join(hits)[:3000])


if __name__ == "__main__":
    main()
