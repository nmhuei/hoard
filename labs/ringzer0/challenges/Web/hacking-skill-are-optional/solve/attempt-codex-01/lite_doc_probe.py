#!/usr/bin/env python3
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError

BASE = Path(__file__).resolve().parent
OUT = BASE / "lite_doc_probe"
OUT.mkdir(exist_ok=True)

ROOTS = [
    "https://ringzer0ctf.com/challenges/wu/297/",
    "https://ringzer0ctf.com/profile/18572/MusicLegend98",
]
URLS = []
for root in ROOTS:
    for params in [
        {"doc": "10674", "lite": "1"},
        {"doc": "10674", "raw": "1"},
        {"doc": "10674", "download": "1"},
        {"doc": "10674", "view": "1"},
        {"lite": "1"},
    ]:
        sep = "&" if "?" in root else "?"
        URLS.append(root + sep + urlencode(params))


def fetch(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"})
    try:
        with urlopen(req, timeout=20) as r:
            return r.status, dict(r.headers), r.read()
    except HTTPError as e:
        return e.code, dict(e.headers), e.read()


def main():
    for i, url in enumerate(URLS):
        status, headers, data = fetch(url)
        path = OUT / f"{i:02d}.body"
        path.write_bytes(data)
        text = data[:200].decode("latin1", "replace")
        print(f"URL[{i}] {url} status={status} type={headers.get('Content-Type')} bytes={len(data)} head={text[:120]!r}")
        full = data.decode("utf-8", "replace")
        for m in re.finditer(r"FLAG-[A-Za-z0-9]+|Hacking skill are optional.{0,200}|10674|writeup.{0,120}|Login.{0,120}", full, re.I | re.S):
            print(" ", re.sub(r"\\s+", " ", m.group(0))[:500])


if __name__ == "__main__":
    main()
