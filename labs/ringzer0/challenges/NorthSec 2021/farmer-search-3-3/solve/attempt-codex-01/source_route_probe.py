#!/usr/bin/env python3
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10358/"

PATHS = [
    "/robots.txt",
    "/sitemap.xml",
    "/.git/HEAD",
    "/.git/config",
    "/composer.json",
    "/composer.lock",
    "/package.json",
    "/index.php",
    "/index.php~",
    "/index.php.bak",
    "/index.php.save",
    "/index.phps",
    "/backup.zip",
    "/source.zip",
    "/app.zip",
    "/css/bootstrap.min.css",
    "/js/bootstrap.min.js",
]


def fetch(path):
    req = urllib.request.Request(
        urllib.parse.urljoin(BASE, path),
        headers={"User-Agent": "codex-farmer3-source-probe/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.status, dict(r.headers), r.read(200000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(10000)
    except Exception as e:
        return "ERR", {}, str(e).encode()


def interesting(status, headers, body):
    if status == 200:
        ct = headers.get("Content-Type", "")
        if b"Farmer Search" not in body or any(x in body[:2000] for x in [b"<?php", b"gitdir", b"[core]", b"{", b"FLAG-"]):
            return True
        if "text/css" in ct or "javascript" in ct:
            return True
    return status in (301, 302, 403)


def main():
    for path in PATHS:
        status, headers, body = fetch(path)
        if interesting(status, headers, body):
            text = body[:2500].decode("utf-8", errors="replace")
            text = re.sub(r"\s+", " ", text)
            print(f"\n=== {path} status={status} ct={headers.get('Content-Type')} len={len(body)}")
            print(text[:1000])


if __name__ == "__main__":
    sys.exit(main())
