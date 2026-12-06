#!/usr/bin/env python3
import hashlib
import http.client
import sys
from urllib.parse import urlparse


BASE = "http://challenges.ringzer0ctf.com:10085/"


def fetch(path="/", headers=None):
    headers = headers or {}
    parsed = urlparse(BASE)
    conn = http.client.HTTPConnection(parsed.hostname, parsed.port, timeout=10)
    conn.request("GET", path, headers=headers)
    resp = conn.getresponse()
    body = resp.read()
    out_headers = dict(resp.getheaders())
    conn.close()
    return resp.status, out_headers, body


def dump_case(name, path="/", headers=None):
    status, headers_out, body = fetch(path, headers)
    print(f"=== {name} ===")
    print(f"status={status}")
    for k, v in headers_out.items():
        if k.lower() in {"set-cookie", "location", "content-type", "server"}:
            print(f"{k}: {v}")
    print(f"sha256={hashlib.sha256(body).hexdigest()} len={len(body)}")
    text = body.decode("utf-8", "replace")
    print(text[:1200])
    print()
    return status, headers_out, text


def main():
    cases = [
        ("plain", "/", {}),
        ("facebook referer", "/", {"Referer": "https://www.facebook.com/"}),
        ("facebook user-agent", "/", {"User-Agent": "facebookexternalhit/1.1"}),
        ("both", "/", {"Referer": "https://www.facebook.com/", "User-Agent": "facebookexternalhit/1.1"}),
        ("mobile", "/", {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)"}),
    ]
    for case in cases:
        dump_case(*case)


if __name__ == "__main__":
    sys.exit(main())
