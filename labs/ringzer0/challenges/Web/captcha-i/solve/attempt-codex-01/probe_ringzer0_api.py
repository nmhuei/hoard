#!/usr/bin/env python3
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
URLS = [
    "https://ringzer0ctf.com/api/challenges/138",
    "https://ringzer0ctf.com/api/challenges",
]


def main():
    for i, url in enumerate(URLS, 1):
        req = Request(url, headers={"User-Agent": "captcha-i-api-recon/1.0"})
        with urlopen(req, timeout=20) as resp:
            raw = resp.read()
        (OUT / f"ringzer0_api_{i}.json").write_bytes(raw)
        print(f"{url} -> len={len(raw)} saved=ringzer0_api_{i}.json")
        text = raw.decode("utf-8", "replace")
        print(text[:2000])
        try:
            data = json.loads(text)
        except Exception:
            continue
        print("json type:", type(data).__name__)
        if isinstance(data, dict):
            print("keys:", sorted(data.keys()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
