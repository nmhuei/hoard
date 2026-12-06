#!/usr/bin/env python3
import re
import sys
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "http://challenges.ringzer0ctf.com:10138/"
OUT = Path(__file__).resolve().parent


def save(name, data, mode="wb"):
    path = OUT / name
    with open(path, mode) as f:
        f.write(data)
    print(f"[saved] {path}")
    return path


def main():
    opener = build_opener(HTTPCookieProcessor())
    req = Request(BASE, headers={"User-Agent": "captcha-i-recon/1.0"})
    r = opener.open(req, timeout=15)
    body = r.read()
    print(f"GET {BASE} -> {r.status} {r.geturl()}")
    print("headers:", dict(r.headers))
    save("recon_index.html", body)
    text = body.decode("utf-8", "replace")
    print("\n--- body preview ---")
    print(text[:2000])
    print("--- links/forms/images ---")
    for m in re.finditer(r"""(?:src|href|action)=["']([^"']+)""", text, re.I):
        u = urljoin(BASE, m.group(1))
        print(m.group(0), "=>", u)
    for tag in re.findall(r"<form\b.*?</form>", text, flags=re.I | re.S):
        print("\nFORM:", tag[:1000])


if __name__ == "__main__":
    sys.exit(main())
