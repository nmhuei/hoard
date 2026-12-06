#!/usr/bin/env python3
import re
import sys
import urllib.request

URL = "https://ringzer0ctf.com/challenges/30?p=adminz"


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "nonce-missing"
    req = urllib.request.Request(URL, headers={"User-Agent": "ctf-probe/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        final_url = r.geturl()
        body = r.read().decode("utf-8", "replace")
    print(f"NONCE={nonce}")
    print(f"final_url={final_url}")
    flag = re.search(r"FLAG-[A-Za-z0-9]+", body)
    print(f"flag={flag.group(0) if flag else ''}")


if __name__ == "__main__":
    main()
