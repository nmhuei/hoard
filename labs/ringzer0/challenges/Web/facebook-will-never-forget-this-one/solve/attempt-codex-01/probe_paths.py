#!/usr/bin/env python3
import http.client
from urllib.parse import urlparse

BASE = "http://challenges.ringzer0ctf.com:10085"

PATHS = [
    "/robots.txt",
    "/.git/HEAD",
    "/index.php",
    "/index.php~",
    "/index.php.bak",
    "/index.php.save",
    "/index.phps",
    "/api.php",
    "/api.php?xml",
    "/api.php~",
    "/api.php.bak",
    "/api.phps",
    "/flag",
    "/flag.txt",
    "/css/bootstrap.min.css",
    "/server-status",
]


def req(method, path):
    p = urlparse(BASE)
    c = http.client.HTTPConnection(p.hostname, p.port, timeout=8)
    c.request(method, path)
    r = c.getresponse()
    b = r.read()
    c.close()
    return r.status, dict(r.getheaders()), b


def main():
    for path in PATHS:
        status, headers, body = req("GET", path)
        ct = headers.get("Content-Type", "")
        print(f"=== {path} status={status} ct={ct} len={len(body)} ===")
        if status not in (404, 403) or path.endswith(("~", ".bak", ".phps", ".save")):
            print(body[:1000].decode("utf-8", "replace"))


if __name__ == "__main__":
    main()
