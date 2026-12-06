#!/usr/bin/env python3
import json
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api/challenges",
    "https://ringzer0ctf.com/api/challenge/234",
    "https://ringzer0ctf.com/api/challenges/234",
]


def main():
    for url in URLS:
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-intake/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                body = r.read(1_000_000)
                print("===", url, r.status, r.headers.get("content-type"), len(body))
                text = body.decode("utf-8", errors="replace")
                print(text[:1000])
                if "Base64 As A Service Reloaded" in text:
                    idx = text.index("Base64 As A Service Reloaded")
                    print("MATCH_CONTEXT", text[max(0, idx - 500):idx + 1000])
        except Exception as exc:
            print("===", url, "ERROR", type(exc).__name__, exc)


if __name__ == "__main__":
    main()
