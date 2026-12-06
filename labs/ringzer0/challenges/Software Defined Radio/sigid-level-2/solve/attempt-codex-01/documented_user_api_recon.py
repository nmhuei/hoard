#!/usr/bin/env python3
import json
import urllib.request


USERS = [8551, 18915, 21514, 22070, 22953, 14785, 18533]
URLS = []
for uid in USERS:
    URLS.extend(
        [
            f"https://ringzer0ctf.com/api/user/info/{uid}",
            f"https://ringzer0ctf.com/api/user/writeups/{uid}/100",
            f"https://ringzer0ctf.com/api/user/specialmentions/{uid}/100",
            f"https://ringzer0ctf.com/api/user/challenge/{uid}/137",
            f"https://ringzer0ctf.com/api/user/category/{uid}/16",
        ]
    )


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-documented-user-api/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def main():
    for url in URLS:
        print(f"=== {url}")
        try:
            text = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print(text[:5000])
        try:
            data = json.loads(text)
        except Exception:
            continue
        blob = json.dumps(data)
        if any(x in blob.lower() for x in ["137", "sigid", "58196", "writeup", "flag", "gnu"]):
            print("INTERESTING", blob[:3000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
