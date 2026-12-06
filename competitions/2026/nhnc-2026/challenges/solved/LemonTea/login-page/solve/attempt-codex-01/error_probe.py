#!/usr/bin/env python3
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urljoin

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"
CASES = [
    ("json", b'{"username":"admin","password":"x"}', {"Content-Type": "application/json", "Accept": "text/html"}),
    ("text", b"username=admin&password=x", {"Content-Type": "text/plain", "Accept": "text/html"}),
    ("bad-form", b"%", {"Content-Type": "application/x-www-form-urlencoded", "Accept": "text/html"}),
    ("huge-fieldname", b"a" * 10000 + b"=x", {"Content-Type": "application/x-www-form-urlencoded", "Accept": "text/html"}),
]


def main():
    for label, body, headers in CASES:
        hdrs = {"User-Agent": "codex-ctf-error-probe/1.0"}
        hdrs.update(headers)
        req = Request(urljoin(BASE, "login"), data=body, headers=hdrs, method="POST")
        try:
            with urlopen(req, timeout=6) as resp:
                status, h, data = resp.status, dict(resp.headers), resp.read(100_000)
        except HTTPError as e:
            status, h, data = e.code, dict(e.headers), e.read(100_000)
        print(f"\n=== {label} status={status} len={len(data)} ctype={h.get('Content-Type','')!r} ===")
        print(data.decode("utf-8", "replace")[:2000])


if __name__ == "__main__":
    main()
