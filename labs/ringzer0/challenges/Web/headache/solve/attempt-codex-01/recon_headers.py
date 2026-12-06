#!/usr/bin/env python3
import os
import re
import sys
import urllib.request
import urllib.error

URL = "https://ringzer0ctf.com/challenges/43"

def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 codex-ctf-recon",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
    )
    cookie = os.environ.get("RINGZER0_COOKIE")
    if cookie:
        req.add_header("Cookie", cookie)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read()
            return resp.geturl(), resp.status, dict(resp.headers.items()), body
    except urllib.error.HTTPError as e:
        return e.geturl(), e.code, dict(e.headers.items()), e.read()

def main():
    final_url, status, headers, body = fetch(URL)
    text = body.decode("utf-8", errors="replace")
    print(f"URL: {URL}")
    print(f"Final URL: {final_url}")
    print(f"Status: {status}")
    print("Headers:")
    for k, v in headers.items():
        print(f"  {k}: {v}")
    print("\nBody markers:")
    for pat in [r"FLAG-[A-Za-z0-9_{}:;.,!?@#$%^&*()+/=~|<>\[\]-]+", r"Answer is closer", r"login", r"Headache"]:
        matches = re.findall(pat, text, flags=re.I)
        print(f"  {pat}: {matches[:5]}")
    print("\nBody preview:")
    print(text[:4000])

if __name__ == "__main__":
    sys.exit(main())
