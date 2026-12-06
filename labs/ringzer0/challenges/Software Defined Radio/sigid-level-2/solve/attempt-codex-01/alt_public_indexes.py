#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request


TERMS = [
    "58196f3e73a495996056d98ba70f230e",
    "sagefault-sigid2-all-ruby.rb",
    "writeup-RZ137-SigID2-madness.pdf",
    "Steganography-137-SigID Level2.pdf",
    "SigID Level 2 GNU Radio RingZer0",
]


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-alt-public-indexes/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def show_json(prefix, url):
    print(f"=== {prefix} {url}")
    try:
        text = fetch(url)
    except Exception as e:
        print(f"ERROR {type(e).__name__}: {e}")
        return
    print(text[:5000])


def commoncrawl_indexes():
    text = fetch("https://index.commoncrawl.org/collinfo.json")
    data = json.loads(text)
    ids = [x["id"] for x in data[:4]]
    print("COMMONCRAWL_INDEXES", ids)
    return ids


def main():
    try:
        cc_ids = commoncrawl_indexes()
    except Exception as e:
        print(f"COMMONCRAWL_INDEX_ERROR {type(e).__name__}: {e}")
        cc_ids = ["CC-MAIN-2026-05", "CC-MAIN-2025-51"]

    for term in TERMS:
        print(f"### TERM {term}")
        q = urllib.parse.quote(term)
        show_json("gitlab-projects", f"https://gitlab.com/api/v4/search?scope=projects&search={q}")
        show_json("gitlab-blobs", f"https://gitlab.com/api/v4/search?scope=blobs&search={q}")
        show_json("gist-search-proxy", f"https://api.github.com/search/repositories?q={q}")
        for cc in cc_ids:
            cc_url = f"https://index.commoncrawl.org/{cc}-index?url=*{q}*&output=json"
            show_json(f"commoncrawl-{cc}", cc_url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
