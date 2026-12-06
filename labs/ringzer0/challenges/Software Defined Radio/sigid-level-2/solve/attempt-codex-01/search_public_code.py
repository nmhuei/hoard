#!/usr/bin/env python3
import json
import urllib.parse
import urllib.request


QUERIES = [
    '"sagefault-sigid2-all-ruby.rb"',
    '"sigid2" "ringzer0"',
    '"SigID Level 2" "GNU Radio"',
    '"58196f3e73a495996056d98ba70f230e"',
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-code-search/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def main():
    for q in QUERIES:
        url = "https://api.github.com/search/code?q=" + urllib.parse.quote(q)
        print(f"=== {q}")
        try:
            data = json.loads(fetch(url))
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print(f"total_count={data.get('total_count')}")
        for item in data.get("items", [])[:10]:
            print(item.get("html_url"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
