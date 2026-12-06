#!/usr/bin/env python3
import re
from urllib.parse import urljoin

import requests


BASE = "http://challenges.ringzer0ctf.com:10189/"
PATHS = [
    "0day.css",
    "clients.php",
    "clients.php~",
    "clients.phps",
    "clients.php.bak",
    "clients.php.txt",
    "index.php",
    "index.php~",
    "index.phps",
    "index.php.bak",
    ".git/HEAD",
    "robots.txt",
    "sitemap.xml",
    "flag",
    "flag.txt",
    "admin.php",
    "login.php",
    "client.php",
]


def compact(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def main():
    s = requests.Session()
    s.headers["User-Agent"] = "codex-ctf-surface"
    for path in PATHS:
        url = urljoin(BASE, path)
        r = s.get(url, timeout=15, allow_redirects=False)
        print(f"=== {path} === {r.status_code} {r.headers.get('content-type')} bytes={len(r.content)}")
        if r.status_code not in {404, 403}:
            print(compact(r.text)[:1500])
        print()


if __name__ == "__main__":
    main()
