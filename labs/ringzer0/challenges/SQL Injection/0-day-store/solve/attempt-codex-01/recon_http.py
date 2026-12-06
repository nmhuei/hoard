#!/usr/bin/env python3
import re
import sys
from urllib.parse import urljoin

import requests


BASE = "http://challenges.ringzer0ctf.com:10189/"


def show(label, response):
    print(f"=== {label} ===")
    print(f"{response.status_code} {response.url}")
    print("headers:", {k: v for k, v in response.headers.items() if k.lower() in {"server", "content-type", "location", "set-cookie"}})
    text = response.text
    print(text[:4000])
    print()


def main():
    session = requests.Session()
    session.headers["User-Agent"] = "codex-ctf-recon"
    r = session.get(BASE, timeout=15)
    show("GET /", r)

    links = sorted(set(re.findall(r'''(?:href|action)=["']([^"']+)''', r.text, re.I)))
    print("links/actions:")
    for link in links:
        print(urljoin(BASE, link))

    forms = re.findall(r"<form\b.*?</form>", r.text, re.I | re.S)
    print(f"forms={len(forms)}")
    for i, form in enumerate(forms):
        print(f"--- form {i} ---")
        print(form[:2000])


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
