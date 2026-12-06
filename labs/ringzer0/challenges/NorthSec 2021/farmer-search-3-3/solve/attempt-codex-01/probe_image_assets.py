#!/usr/bin/env python3
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10358/image/848bedc8841241cf5f6ba94dd97c9e20/"
NAMES = [
    "cow.png", "potato.png", "carot.png", "goat.png",
    "admin.png", "administrator.png", "flag.png", "FLAG.png", "secret.png",
    "password.png", "login.png", "user.png", "hidden.png", "key.png",
    "cow.jpg", "potato.jpg", "carrot.png", "carrot.jpg",
]


def fetch(name):
    req = urllib.request.Request(urllib.parse.urljoin(BASE, name), headers={"User-Agent": "codex-farmer3-image/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            data = r.read(64)
            return r.status, dict(r.headers), data
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(64)


def main():
    for name in NAMES:
        status, headers, data = fetch(name)
        print(f"{name}: status={status} ct={headers.get('Content-Type')} len={headers.get('Content-Length')} head={data[:16]!r}")


if __name__ == "__main__":
    sys.exit(main())
