#!/usr/bin/env python3
import urllib.request


URLS = [
    "https://ringzer0ctf.com/challenges/137",
    "https://ringzer0ctf.com/challenges/137/download",
    "https://ringzer0ctf.com/challenges/137/file",
    "https://ringzer0ctf.com/files/58196f3e73a495996056d98ba70f230e.zip",
    "https://ringzer0ctf.com/download/58196f3e73a495996056d98ba70f230e.zip",
    "https://ringzer0ctf.com/d/58196f3e73a495996056d98ba70f230e.zip",
    "https://ringzer0ctf.com/challenges/wu/137/?doc=12713",
]


def main():
    for url in URLS:
        print(f"=== {url}")
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-intake-probe/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read(256)
                print(f"status={r.status} url={r.geturl()} type={r.headers.get('content-type')} head={body[:80]!r}")
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
