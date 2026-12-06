#!/usr/bin/env python3
import os
import re
import sys
import urllib.parse
import urllib.request


CHALLENGE_URL = "https://ringzer0ctf.com/challenges/27"
USER = "admin"
PASSWORD_CODES = [74, 97, 118, 97, 83, 99, 114, 105, 112, 116, 73, 115, 83, 101, 99, 117, 114, 101]
PASSWORD = "".join(chr(c) for c in PASSWORD_CODES)


def fetch_with_password(cookie: str) -> str:
    url = CHALLENGE_URL + "?" + urllib.parse.urlencode({"p": PASSWORD})
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ctf-solver-js-client-validation/1.0",
            "Accept": "text/html,*/*",
            "Cookie": cookie,
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", "replace")


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("VERIFY_NONCE", "NO_NONCE")
    print(f"NONCE={nonce}")
    print(f"user={USER}")
    print(f"password={PASSWORD}")

    cookie = os.environ.get("RINGZERO_COOKIE", "")
    if not cookie:
        print("RINGZERO_COOKIE not set; verified JS credential reconstruction only.")
        return 2

    body = fetch_with_password(cookie)
    match = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", body)
    if not match:
        text = re.sub(r"\\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()
        print("No FLAG-* token found in authenticated response.")
        print(text[:700])
        return 1

    print(match.group(0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
