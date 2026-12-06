#!/usr/bin/env python3
from urllib.request import Request, build_opener
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlencode

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"
PATHS = [
    "swagger", "swagger/index.html", "swagger/v1/swagger.json", "openapi.json",
    ".well-known/openid-configuration", ".well-known/change-password",
    "health", "healthz", "ready", "metrics",
    "trace", "elmah", "MiniProfiler", "hangfire", "diagnostics",
]
METHODS = ["GET", "HEAD", "OPTIONS", "POST", "PUT", "DELETE", "TRACE"]


def req(path, method="GET", body=None):
    data = None if body is None else body
    r = Request(urljoin(BASE, path), data=data, method=method, headers={"User-Agent": "codex-ctf-framework-probe/1.0"})
    try:
        with build_opener().open(r, timeout=6) as resp:
            return resp.status, dict(resp.headers), resp.read(100_000)
    except HTTPError as e:
        return e.code, dict(e.headers), e.read(50_000)
    except URLError as e:
        return "ERR", {}, str(e).encode()


def line(label, status, headers, body):
    if status != 404 or len(body) > 0:
        text = body.decode("utf-8", "replace").replace("\n", "\\n")[:220]
        print(f"{label:35s} status={status} len={len(body)} allow={headers.get('Allow','')!r} ctype={headers.get('Content-Type','')!r} body={text}")


def main():
    for path in PATHS:
        line("/" + path, *req(path))
    for path in ["", "login", "whoami", "logout"]:
        for method in METHODS:
            body = urlencode({"username": "victim", "password": "x"}).encode() if method == "POST" and path == "login" else None
            line(f"{method} /{path}", *req(path, method, body))


if __name__ == "__main__":
    main()
