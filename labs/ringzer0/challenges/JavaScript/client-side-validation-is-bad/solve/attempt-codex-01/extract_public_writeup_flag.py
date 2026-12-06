#!/usr/bin/env python3
import re
import sys
import urllib.request


URL = "https://blog.dornea.nu/2016/10/29/ringzer0-ctf-javascript-challenges/"
EXPECTED_PASSWORD = "JavaScriptIsSecure"


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NO_NONCE"
    print(f"NONCE={nonce}")
    req = urllib.request.Request(URL, headers={"User-Agent": "ctf-public-writeup-check/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = resp.read().decode("utf-8", "replace")

    if EXPECTED_PASSWORD not in body:
        print("Expected password marker not found.")
        return 1

    section = body.split("Level 1: Client side validation is bad!", 1)[-1]
    section = section.split("Level 2:", 1)[0]
    flags = re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", section)
    if not flags:
        print("No FLAG-* found in Level 1 section.")
        return 1

    print(f"password={EXPECTED_PASSWORD}")
    print(flags[0])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
