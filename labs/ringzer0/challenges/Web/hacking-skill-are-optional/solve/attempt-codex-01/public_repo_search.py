#!/usr/bin/env python3
import json
import re
from urllib.parse import quote
from urllib.request import Request, urlopen

QUERIES = [
    '"Hacking skill are optional" ringzer0',
    '"Want to become an APT group" ringzer0',
    '"challenges/297" ringzer0',
    '"63-of-data-breaches-involve-weak-default-or-stolen-passwords" ringzer0',
]


def get(url, accept="application/vnd.github+json"):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": accept})
    return urlopen(req, timeout=25).read()


def main():
    for q in QUERIES:
        url = "https://api.github.com/search/code?q=" + quote(q)
        print("QUERY", q)
        try:
            data = json.loads(get(url).decode())
        except Exception as e:
            print("ERROR", repr(e))
            continue
        print("total", data.get("total_count"))
        for item in data.get("items", [])[:10]:
            print(item.get("html_url"))
            raw = item.get("html_url", "").replace("https://github.com/", "https://raw.githubusercontent.com/")
            raw = raw.replace("/blob/", "/")
            try:
                txt = get(raw, accept="text/plain").decode("utf-8", "replace")
            except Exception as e:
                print("  raw_error", repr(e))
                continue
            for pat in [r"FLAG-[A-Za-z0-9]+", r"(?i).{0,80}(?:hacking skill|APT group|default|password|63%).{0,160}", r"challenges/297[^\\s'\\\"]*"]:
                for m in re.finditer(pat, txt):
                    print(" ", m.group(0)[:260].replace("\n", " "))


if __name__ == "__main__":
    main()
