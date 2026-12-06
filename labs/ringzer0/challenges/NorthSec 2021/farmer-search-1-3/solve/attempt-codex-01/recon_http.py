#!/usr/bin/env python3
import hashlib
import re
import sys
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10356/"


def fetch(path="/"):
    url = urllib.parse.urljoin(BASE, path)
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-recon/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = r.read()
        return url, r.status, dict(r.headers), data


def main():
    url, status, headers, data = fetch("/")
    text = data.decode("utf-8", errors="replace")
    print(f"url={url}")
    print(f"status={status}")
    print(f"sha256={hashlib.sha256(data).hexdigest()}")
    print("headers:")
    for k, v in headers.items():
        print(f"  {k}: {v}")
    print("\nlinks:")
    for m in re.finditer(r'''(?:href|src)=["']([^"']+)["']''', text, re.I):
        print(f"  {m.group(1)}")
    print("\nforms/actions:")
    for m in re.finditer(r"<form\\b[^>]*>(.*?)</form>", text, re.I | re.S):
        form = m.group(0)
        action = re.search(r'''action=["']?([^"'>\\s]+)''', form, re.I)
        method = re.search(r'''method=["']?([^"'>\\s]+)''', form, re.I)
        print(f"  method={(method.group(1) if method else 'GET')} action={(action.group(1) if action else url)}")
        for im in re.finditer(r'''<input\\b[^>]*>''', form, re.I):
            print(f"    {im.group(0)}")
    print("\nbody:")
    print(text[:12000])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        raise
