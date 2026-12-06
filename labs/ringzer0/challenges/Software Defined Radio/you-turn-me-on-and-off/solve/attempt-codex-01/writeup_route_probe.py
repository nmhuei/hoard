#!/usr/bin/env python3
import os
import re
import urllib.error
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "work", "writeup_routes")
IDS = ["12544", "12711", "12723", "14599"]
ROUTES = []
for i in IDS:
    ROUTES.extend(
        [
            f"https://ringzer0ctf.com/api/writeup/info/{i}",
            f"https://ringzer0ctf.com/api/writeup/{i}",
            f"https://ringzer0ctf.com/api/challenge/writeup/{i}",
            f"https://ringzer0ctf.com/challenges/wu/332/?doc={i}",
            f"https://ringzer0ctf.com/challenges/wu/332/?doc={i}&lite=1",
        ]
    )


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), str(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), str(e.headers), e.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for url in ROUTES:
        status, final, headers, body = fetch(url)
        name = re.sub(r"[^A-Za-z0-9]+", "_", url)
        open(os.path.join(OUT, name + ".body"), "wb").write(body)
        open(os.path.join(OUT, name + ".headers"), "w").write(f"{status} {final}\n{headers}")
        print(status, len(body), final, body[:80].replace(b"\n", b" "))


if __name__ == "__main__":
    main()
