#!/usr/bin/env python3
import re
import sys
import urllib.request

URL = "https://blog.dornea.nu/2016/10/29/ringzer0-ctf-javascript-challenges/"
EXPECTED_PASSWORD = "adminz"
EXPECTED_HASH = "b89356ff6151527e89c4f3e3d30c8e6586c63962"


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "nonce-missing"
    req = urllib.request.Request(URL, headers={"User-Agent": "ctf-writeup-check/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", "replace")
    if EXPECTED_PASSWORD not in body or EXPECTED_HASH not in body:
        raise SystemExit("writeup did not contain expected hash/password markers")
    section = body[body.find("Level 2: Hashing is more secure"):body.find("Level 3:")]
    flags = re.findall(r"FLAG-[A-Za-z0-9]+", section)
    print(f"NONCE={nonce}")
    print(f"markers=password:{EXPECTED_PASSWORD} sha1:{EXPECTED_HASH}")
    print(flags[0] if flags else "")


if __name__ == "__main__":
    main()
