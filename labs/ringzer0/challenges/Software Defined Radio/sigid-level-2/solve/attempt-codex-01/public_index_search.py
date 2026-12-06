#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request


QUERIES = [
    "sagefault-sigid2-all-ruby.rb",
    "writeup-RZ137-SigID2-madness.pdf",
    "Steganography-137-SigID Level2.pdf",
    "58196f3e73a495996056d98ba70f230e",
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-index-search/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def main():
    for q in QUERIES:
        print(f"=== grep.app {q}")
        url = "https://grep.app/api/search?q=" + urllib.parse.quote(q)
        try:
            data = json.loads(get(url))
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print("facets", data.get("facets", {}))
        print("hits", data.get("hits", {}).get("total"))
        for hit in data.get("hits", {}).get("hits", [])[:10]:
            repo = hit.get("repo", {})
            path = hit.get("path", {})
            print(repo.get("raw"), path.get("raw"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
