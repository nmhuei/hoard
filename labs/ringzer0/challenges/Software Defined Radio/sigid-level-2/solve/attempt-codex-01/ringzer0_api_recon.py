#!/usr/bin/env python3
import json
import urllib.request


URLS = [
    "https://ringzer0ctf.com/api/challenges/137",
    "https://ringzer0ctf.com/api/challenge/137",
    "https://ringzer0ctf.com/api/challenge/info/137",
    "https://ringzer0ctf.com/api/challenge/writeups/137/50",
    "https://ringzer0ctf.com/api/challenges",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-api-recon/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def main():
    for url in URLS:
        print(f"=== {url}")
        try:
            text = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print(text[:3000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
