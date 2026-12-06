#!/usr/bin/env python3
import urllib.error
import urllib.request

URLS = [
    "https://ringzer0ctf.com/challenges/234/download",
    "https://ringzer0ctf.com/challenges/234/file",
    "https://ringzer0ctf.com/challenges/234/ba2a79a6f0f5c5d4791610ae404a4344.zip",
    "https://ringzer0ctf.com/files/ba2a79a6f0f5c5d4791610ae404a4344.zip",
    "https://ringzer0ctf.com/challenges/files/ba2a79a6f0f5c5d4791610ae404a4344.zip",
]


def main():
    for url in URLS:
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-intake/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                data = r.read(256)
                print(url, "status", r.status, "type", r.headers.get("content-type"), "head", data[:80].replace(b"\n", b" "))
        except urllib.error.HTTPError as exc:
            print(url, "http", exc.code, exc.reason)
        except Exception as exc:
            print(url, "error", type(exc).__name__, exc)


if __name__ == "__main__":
    main()
