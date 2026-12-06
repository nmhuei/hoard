#!/usr/bin/env python3
import re
import sys
import urllib.request

URL = "https://blog.circusmonkeysecurity.com/2019/10/ringzer0ctf-web-area-51.html"


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NO_NONCE"
    print(f"NONCE={nonce}")
    req = urllib.request.Request(
        URL,
        headers={
            "User-Agent": "ctf-solver-area51-public-corroboration/1.0",
            "Accept": "text/html,*/*",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        body = r.read().decode("utf-8", "replace")
    flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", body)))
    for flag in flags:
        print(flag)
    return 0 if flags else 1


if __name__ == "__main__":
    raise SystemExit(main())
