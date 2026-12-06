#!/usr/bin/env python3
import os
import re
import sys
import urllib.request
import urllib.error

URL = "https://ringzer0ctf.com/challenges/48"


def request_put(cookie: str) -> str:
    req = urllib.request.Request(
        URL,
        method="PUT",
        headers={
            "User-Agent": "ctf-solver-area51/1.0",
            "Accept": "text/html,*/*",
            "Cookie": cookie,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.read().decode("utf-8", "replace")


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("VERIFY_NONCE", "NO_NONCE")
    cookie = os.environ.get("RINGZERO_COOKIE", "")
    print(f"NONCE={nonce}")
    if not cookie:
        print("Set RINGZERO_COOKIE to the logged-in RingZer0 Cookie header, then rerun.")
        return 2
    body = request_put(cookie)
    flag = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", body)
    if not flag:
        print("No FLAG-* token found in PUT response.")
        print(re.sub(r"\\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()[:500])
        return 1
    print(flag.group(0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
