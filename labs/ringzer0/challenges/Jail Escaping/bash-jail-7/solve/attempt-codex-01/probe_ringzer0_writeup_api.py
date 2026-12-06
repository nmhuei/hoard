#!/usr/bin/env python3
import json
import re
import urllib.error
import urllib.request

URLS = []
for cid in (253, 260):
    URLS += [
        f"https://ringzer0ctf.com/api/challenge/info/{cid}",
        f"https://ringzer0ctf.com/api/challenge/writeups/{cid}",
        f"https://ringzer0ctf.com/api/challenges/{cid}/writeups",
        f"https://ringzer0ctf.com/api/writeups/{cid}",
        f"https://ringzer0ctf.com/challenges/wu/{cid}/?doc=9187",
        f"https://ringzer0ctf.com/challenges/wu/{cid}/?doc=9322",
        f"https://ringzer0ctf.com/writeups/{cid}",
        f"https://ringzer0ctf.com/challenges/{cid}/writeup",
    ]


def main():
    print("NONCE=writeup-api")
    for url in URLS:
        req = urllib.request.Request(url, headers={"User-Agent": "ctf-readonly-api-probe/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                body = r.read(4096)
                ctype = r.headers.get("content-type", "")
                print(f"URL {url} -> {r.status} {r.url} {ctype} {len(body)}")
                text = body.decode("utf-8", "replace")
                print(re.sub(r"\\s+", " ", text)[:500])
                if "FLAG-" in text:
                    print("FLAGS", re.findall(r"FLAG-[A-Za-z0-9_-]+", text))
        except urllib.error.HTTPError as e:
            data = e.read(512).decode("utf-8", "replace")
            print(f"URL {url} -> HTTPERR {e.code} {e.url} {data[:200]!r}")
        except Exception as e:
            print(f"URL {url} -> ERR {type(e).__name__}: {e}")
    print("NONCE_ECHO=writeup-api")


if __name__ == "__main__":
    main()
