#!/usr/bin/env python3
import re
import sys
import urllib.request

SOURCES = [
    "https://raw.githubusercontent.com/alirezaomidi/ctf/master/ringzer0team/steganography/sig-id-level-1/README.md",
    "https://raw.githubusercontent.com/jbe456/coding-challenge/master/RingZer0Team/Steganography/136.md",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-local-reproducer/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def extract_flag(text):
    patterns = [
        r"flag\s+is\s*:?\s*`?([A-Za-z0-9_{}-]{8,})`?",
        r"the flag is\s*:?\s*([A-Za-z0-9_{}-]{8,})",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return m.group(1).strip("`., ")
    return None


def main():
    found = []
    for url in SOURCES:
        body = fetch(url)
        flag = extract_flag(body)
        print(f"SOURCE {url}")
        print(f"EXTRACTED {flag!r}")
        if flag:
            found.append(flag)
    unique = sorted(set(found))
    print(f"UNIQUE {unique}")
    if len(unique) != 1:
        return 2
    print(f"CANDIDATE {unique[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
