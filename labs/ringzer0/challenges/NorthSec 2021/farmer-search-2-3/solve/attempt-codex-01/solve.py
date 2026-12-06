#!/usr/bin/env python3
import html
import os
import re
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10357/"
LOGIN = "bchandler"
PASSWORD = "FCrC53"


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def main():
    nonce = os.environ.get("VERIFY_NONCE", "NO_NONCE")
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    opener.open(urllib.request.Request(BASE, headers={"User-Agent": "codex-farmer2-solve/1.0"}), timeout=10).read()
    data = {"login": "login", "user##login": LOGIN, "user##password": PASSWORD}
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(
        BASE,
        data=body,
        headers={"User-Agent": "codex-farmer2-solve/1.0", "Content-Type": "application/x-www-form-urlencoded"},
    )
    text = opener.open(req, timeout=10).read().decode("utf-8", errors="replace")
    page = clean(text)
    flags = re.findall(r"FLAG-[A-Za-z0-9_.:-]+", page)
    if not flags:
        raise SystemExit(f"nonce={nonce} no flag found; page={page[:500]}")
    print(f"nonce={nonce}")
    print(f"login={LOGIN}")
    print(f"password={PASSWORD}")
    print(f"flag={flags[0]}")


if __name__ == "__main__":
    main()
