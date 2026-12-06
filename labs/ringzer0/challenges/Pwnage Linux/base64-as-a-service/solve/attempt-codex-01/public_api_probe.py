#!/usr/bin/env python3
import json
import urllib.error
import urllib.request

URLS = [
    "https://ringzer0ctf.com/api/categories",
    "https://ringzer0ctf.com/api/challenges",
    "https://ringzer0ctf.com/api/challenges/232",
    "https://ringzer0ctf.com/api/challenge/232",
    "https://ringzer0ctf.com/api/challenge/info/232",
    "https://ringzer0ctf.com/api/challenge/writeups/232",
    "https://ringzer0ctf.com/api/challenge/writeups/232/8",
    "https://ringzer0ctf.com/challenges/wu/232/",
    "https://ringzer0ctf.com/writeups/writeup_232.pdf",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-intake-readonly/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            body = resp.read(2000)
            return resp.status, resp.geturl(), resp.headers.get("content-type", ""), body
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.headers.get("content-type", ""), e.read(1000)
    except Exception as e:
        return "ERR", url, type(e).__name__, str(e).encode()


def main():
    for url in URLS:
        status, final, ctype, body = fetch(url)
        print(f"=== {url} ===")
        print(f"status={status} final={final} ctype={ctype}")
        try:
            parsed = json.loads(body)
            print(json.dumps(parsed, indent=2)[:1600])
        except Exception:
            print(body[:800].decode("utf-8", "replace").replace("\n", "\\n"))


if __name__ == "__main__":
    main()
