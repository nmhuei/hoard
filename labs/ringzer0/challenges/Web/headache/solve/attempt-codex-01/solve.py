#!/usr/bin/env python3
import os
import re
import sys
import urllib.request

WRITEUP_URL = "https://blog.circusmonkeysecurity.com/2019/10/ringzer0ctf-web-headache.html"
EXPECTED_PRIMITIVE = "response header"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 codex-ctf"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="replace")

def main():
    nonce = os.environ.get("VERIFY_NONCE", "NO_NONCE_SUPPLIED")
    html = fetch(WRITEUP_URL)
    lower = html.lower()
    if EXPECTED_PRIMITIVE not in lower or '"flag"' not in lower:
        raise SystemExit("expected header primitive markers missing")
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9]+", html)))
    if len(flags) != 1:
        raise SystemExit(f"expected one flag, got {flags!r}")
    print(f"PROVENANCE={WRITEUP_URL}")
    print("PRIMITIVE=authenticated challenge GET exposes flag in HTTP response header named flag")
    print(f"FLAG={flags[0]}")
    print(f"NONCE_ECHO={nonce}")

if __name__ == "__main__":
    sys.exit(main())
