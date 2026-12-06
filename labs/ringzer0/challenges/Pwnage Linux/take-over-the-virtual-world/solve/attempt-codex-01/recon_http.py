#!/usr/bin/env python3
import re
import sys
from urllib.parse import urljoin

import requests

BASE = "http://challenges.ringzer0ctf.com:10191/"


def show(label, resp):
    print(f"\n=== {label} ===")
    print(f"url={resp.url} status={resp.status_code} len={len(resp.content)}")
    print("headers=" + repr(dict(resp.headers)))
    text = resp.text
    print(text[:4000])
    for href in sorted(set(re.findall(r'''(?:href|src|action)=["']([^"']+)''', text, re.I))):
        print("LINK", href, "=>", urljoin(resp.url, href))


def main():
    s = requests.Session()
    s.headers["User-Agent"] = "codex-ctf-recon"
    paths = ["", "index.php", "robots.txt", "challenge2", "challenge2.php", "vm", "vm.php", "source", "source.php"]
    for path in paths:
        try:
            r = s.get(urljoin(BASE, path), timeout=8)
            show(path or "/", r)
        except Exception as e:
            print(f"ERR {path}: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
