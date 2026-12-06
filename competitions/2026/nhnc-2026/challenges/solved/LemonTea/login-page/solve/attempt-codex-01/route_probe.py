#!/usr/bin/env python3
from http.cookiejar import CookieJar
from urllib.parse import urlencode, urljoin
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError, URLError

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"
PATHS = """
about account auth authorized claims claim cookie cookies current debug env error files getflag health hello
home index info internal isadmin me member members my page panel ping private readme root secure secret secret-page
signin signed signedin status test user users victim welcome whoami win wwwroot
admin/flag admin/home admin/index admin/panel admin/secret
api/flag api/me api/user api/users api/whoami api/admin api/secret
Flag/Index Home/Index Home/Secret Home/Flag Account/Manage Account/Info Account/Claims
""".split()


def fetch(opener, path, data=None, method=None):
    url = urljoin(BASE, path)
    body = None if data is None else urlencode(data).encode()
    req = Request(url, data=body, headers={"User-Agent": "codex-ctf-route-probe/1.0"}, method=method)
    try:
        with opener.open(req, timeout=5) as resp:
            return resp.geturl(), resp.status, dict(resp.headers), resp.read(200_000)
    except HTTPError as e:
        return e.geturl(), e.code, dict(e.headers), e.read(100_000)
    except URLError as e:
        return url, "ERR", {}, str(e).encode()


def sample(body):
    return body.decode("utf-8", "replace").replace("\n", "\\n")[:300]


def main():
    for auth in (False, True):
        opener = build_opener(HTTPCookieProcessor(CookieJar()))
        if auth:
            fetch(opener, "login", {"username": "victim", "password": "x"})
        print(f"\n### auth={auth}")
        for path in PATHS:
            final, status, headers, body = fetch(opener, path)
            interesting = status not in (404,) or len(body) > 0
            if interesting:
                print(f"/{path:22s} status={status} final={final} len={len(body)} ctype={headers.get('Content-Type','')!r} body={sample(body)}")


if __name__ == "__main__":
    main()
