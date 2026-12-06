#!/usr/bin/env python3
import re
from pathlib import Path
from urllib.parse import quote

import requests


BASE = "http://challenges.ringzer0ctf.com:10350"
OUT = Path("solve/attempt-codex-01/route_bodies")

ROUTES = [
    "/login",
    "/home",
    "/index.php",
    "/portal",
    "/dashboard",
    "/admin",
    "/flag",
    "/logout",
    "/robots.txt",
    "/.well-known/security.txt",
    "/css/bootstrap.min.css",
    "/js/bootstrap.bundle.min.js",
    "/app",
    "/user",
    "/users",
    "/profile",
    "/jwt",
    "/token",
    "/public.pem",
    "/key.pem",
    "/.git/HEAD",
]


def clean_name(route):
    return quote(route.strip("/") or "root", safe="").replace("%", "_")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": "codex-ctf-route-dump/1.0"})
    for route in ROUTES:
        resp = session.get(BASE + route, timeout=15, allow_redirects=False)
        name = clean_name(route) + ".html"
        path = OUT / name
        path.write_text(resp.text, encoding="utf-8", errors="replace")
        title = re.findall(r"<title[^>]*>(.*?)</title>", resp.text, flags=re.I | re.S)
        warnings = re.findall(r"(?:Warning|Fatal error|Notice):[^<]+", resp.text, flags=re.I)
        print(f"{route} status={resp.status_code} len={len(resp.text)} loc={resp.headers.get('Location')} ctype={resp.headers.get('Content-Type')} title={title[:1]} file={path}")
        for warning in warnings[:4]:
            print("  warn:", re.sub(r"\s+", " ", warning))
        text = re.sub(r"<[^>]+>", " ", resp.text)
        text = re.sub(r"\s+", " ", text).strip()
        print("  text:", text[:300])


if __name__ == "__main__":
    raise SystemExit(main())
