#!/usr/bin/env python3
import re
import sys
import urllib.request
import urllib.error

URLS = [
    "https://ringzer0ctf.com/challenges/48",
    "https://ringzer0team.com/challenges/48",
]


def fetch(url: str, method: str) -> tuple[int | None, str]:
    req = urllib.request.Request(
        url,
        method=method,
        headers={
            "User-Agent": "ctf-solver-method-check/1.0",
            "Accept": "text/html,*/*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NO_NONCE"
    print(f"NONCE={nonce}")
    for url in URLS:
        print(f"=== {url} ===")
        for method in ("GET", "PUT"):
            status, body = fetch(url, method)
            print(f"--- {method} status={status} len={len(body)} ---")
            m = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", body)
            if m:
                print(f"FLAG={m.group(0)}")
            else:
                text = re.sub(r"<[^>]+>", " ", body)
                text = re.sub(r"\s+", " ", text).strip()
                print(text[:500])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
