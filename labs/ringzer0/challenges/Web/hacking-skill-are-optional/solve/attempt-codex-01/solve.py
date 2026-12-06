#!/usr/bin/env python3
import os
import re
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "https://ringzer0ctf.com/challenges/297"


def fetch(url, cookie):
    req = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Cookie": cookie,
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    return urlopen(req, timeout=20).read().decode("utf-8", "replace")


def main():
    nonce = os.environ.get("NONCE", "NO_NONCE")
    cookie = os.environ.get("RINGZERO_COOKIE", "")
    if not cookie:
        print(f"NONCE={nonce}")
        print("RINGZERO_COOKIE not set; cannot read the account-bound RingZer0 flag.")
        return 2

    candidates = [
        BASE,
        BASE + "?" + urlencode({"p": "password"}),
        BASE + "?" + urlencode({"p": "admin"}),
        BASE + "?" + urlencode({"p": "default"}),
        BASE + "?" + urlencode({"p": "weak"}),
        BASE + "?" + urlencode({"p": "stolen"}),
        BASE + "?" + urlencode({"p": "credentials"}),
    ]
    seen = set()
    for url in candidates:
        html = fetch(url, cookie)
        seen.add(url)
        m = re.search(r"FLAG-[A-Za-z0-9]+", html)
        if m:
            print(f"NONCE={nonce}")
            print(f"URL={url}")
            print(f"FLAG={m.group(0)}")
            return 0
    print(f"NONCE={nonce}")
    print("No FLAG-* found in tested authenticated URLs:")
    for url in sorted(seen):
        print(url)
    return 1


if __name__ == "__main__":
    sys.exit(main())
