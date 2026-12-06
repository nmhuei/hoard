#!/usr/bin/env python3
import re
import sys
import urllib.parse
import urllib.request


URL = "https://ringzer0ctf.com/challenges/27"
PASSWORD = "JavaScriptIsSecure"


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NO_NONCE"
    target = URL + "?" + urllib.parse.urlencode({"p": PASSWORD})
    print(f"NONCE={nonce}")
    req = urllib.request.Request(target, headers={"User-Agent": "ctf-public-read/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        final_url = resp.geturl()
        body = resp.read().decode("utf-8", "replace")
    print(f"final_url={final_url}")
    match = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", body)
    if match:
        print(match.group(0))
        return 0
    text = re.sub(r"\\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()
    print(text[:500])
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
