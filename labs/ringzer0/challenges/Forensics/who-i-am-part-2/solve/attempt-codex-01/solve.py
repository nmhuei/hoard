#!/usr/bin/env python3
import os
import re
import subprocess
import json
import urllib.parse
import urllib.request

DOMAIN = "ringzer0ctf.com"


def main() -> int:
    nonce = os.environ.get("VERIFY_NONCE", "nonce-missing")
    try:
        out = subprocess.check_output(["dig", "+short", "TXT", DOMAIN], text=True, timeout=20)
    except (FileNotFoundError, subprocess.SubprocessError):
        url = "https://dns.google/resolve?" + urllib.parse.urlencode({"name": DOMAIN, "type": "TXT"})
        with urllib.request.urlopen(url, timeout=20) as resp:
            data = json.loads(resp.read().decode())
        answers = data.get("Answer", [])
        out = "\n".join(answer.get("data", "") for answer in answers)
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}./+=:-]+", out)))
    print(f"VERIFY-{nonce}")
    print(out.strip())
    if not flags:
        raise SystemExit("no FLAG-* TXT record found")
    print(flags[0])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
