#!/usr/bin/env python3
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlencode

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"
PATHS = [
    "css",
    "css?x=1",
    "login?ReturnUrl=http://example.com/",
    "login?ReturnUrl=//example.com/",
    "login?ReturnUrl=%2f%2fexample.com%2f",
    "admin/hint-token",
    "admin/hint-token?ReturnUrl=http://example.com/",
    "%2f%2fexample.com/",
    "\\\\example.com\\x",
    "/\\\\example.com/x",
]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch(path, auth=False):
    opener = build_opener(NoRedirect)
    if auth:
        try:
            opener.open(Request(urljoin(BASE, "login?ReturnUrl=x"), headers={"User-Agent": "codex-redirect-probe/1.0"}), timeout=5).read()
        except Exception:
            pass
    req = Request(urljoin(BASE, path), headers={"User-Agent": "codex-redirect-probe/1.0"})
    try:
        with opener.open(req, timeout=6) as resp:
            return resp.status, dict(resp.headers), resp.read(20_000)
    except HTTPError as e:
        return e.code, dict(e.headers), e.read(20_000)
    except URLError as e:
        return "ERR", {}, str(e).encode()


def main():
    for auth in (False, True):
        print(f"\n### auth={auth}")
        for path in PATHS:
            status, headers, body = fetch(path, auth)
            loc = headers.get("Location", "")
            text = body.decode("utf-8", "replace").replace("\n", "\\n")[:180]
            if status != 404 or loc or body:
                print(f"/{path:45s} status={status} loc={loc!r} len={len(body)} ctype={headers.get('Content-Type','')!r} body={text}")


if __name__ == "__main__":
    main()
