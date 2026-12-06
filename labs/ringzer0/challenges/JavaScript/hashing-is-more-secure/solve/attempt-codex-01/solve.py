#!/usr/bin/env python3
import hashlib
import os
import re
import sys
import urllib.request

CHALLENGE_URL = "https://ringzer0ctf.com/challenges/30"
TARGET_SHA1 = "b89356ff6151527e89c4f3e3d30c8e6586c63962"
PASSWORD = "adminz"


def fetch(url, cookie=""):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-solve/1.0"})
    if cookie:
        req.add_header("Cookie", cookie)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.geturl(), r.read().decode("utf-8", "replace")


def extract_flag(text):
    m = re.search(r"FLAG-[A-Za-z0-9]+", text)
    return m.group(0) if m else ""


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "nonce-missing"
    digest = hashlib.sha1(PASSWORD.encode()).hexdigest()
    print(f"NONCE={nonce}")
    print(f"password={PASSWORD}")
    print(f"sha1={digest}")
    if digest != TARGET_SHA1:
        raise SystemExit("SHA1 mismatch")

    cookie = os.environ.get("RINGZERO_COOKIE", "")
    if not cookie:
        print("RINGZERO_COOKIE not set; cannot read account-specific flag.")
        return

    final_url, body = fetch(f"{CHALLENGE_URL}?p={PASSWORD}", cookie)
    print(f"final_url={final_url}")
    flag = extract_flag(body)
    if not flag:
        raise SystemExit("No FLAG-* found in authenticated response")
    print(flag)


if __name__ == "__main__":
    main()
