#!/usr/bin/env python3
import os
import re
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10356/"
LOGIN = "EROTLUND"
PASSWORD = "AtS2hm"


def main():
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    body = urllib.parse.urlencode({
        "login": "login",
        "user##login": LOGIN,
        "user##password": PASSWORD,
    }).encode()
    req = urllib.request.Request(
        BASE,
        data=body,
        headers={"User-Agent": "codex-ctf-solve/1.0", "Content-Type": "application/x-www-form-urlencoded"},
    )
    with opener.open(req, timeout=15) as r:
        text = r.read().decode("utf-8", errors="replace")
    m = re.search(r"FLAG-[A-Za-z0-9_-]+", text)
    if not m:
        raise SystemExit("flag not found")
    nonce = os.environ.get("VERIFY_NONCE", "")
    if nonce:
        print(f"NONCE={nonce}")
    print(m.group(0))


if __name__ == "__main__":
    main()
