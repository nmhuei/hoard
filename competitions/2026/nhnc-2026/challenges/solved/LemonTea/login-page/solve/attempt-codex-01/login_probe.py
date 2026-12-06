#!/usr/bin/env python3
from html.parser import HTMLParser
from http.cookiejar import CookieJar
from urllib.parse import urlencode, urljoin
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src", "action"):
            if key in attrs:
                self.links.append((tag, key, attrs[key], urljoin(BASE, attrs[key])))


def fetch(opener, path, data=None, method=None):
    url = urljoin(BASE, path)
    body = None if data is None else urlencode(data).encode()
    req = Request(url, data=body, headers={"User-Agent": "codex-ctf-login-probe/1.0"}, method=method)
    try:
        with opener.open(req, timeout=10) as resp:
            return resp.geturl(), resp.status, dict(resp.headers), resp.read(500_000)
    except HTTPError as e:
        return e.geturl(), e.code, dict(e.headers), e.read(100_000)


def dump(label, result):
    final, status, headers, body = result
    print(f"\n=== {label} ===")
    print(f"status={status} final={final} length={len(body)}")
    for key in ("Content-Type", "Location", "Set-Cookie"):
        if key in headers:
            print(f"{key}: {headers[key]}")
    text = body.decode("utf-8", "replace")
    print(text[:5000])
    parser = LinkParser()
    if b"<html" in body[:2000].lower():
        parser.feed(text)
        for link in parser.links:
            print(f"LINK {link!r}")


def main():
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    dump("GET /login before", fetch(opener, "login"))
    dump("POST /login", fetch(opener, "login", {"username": "victim", "password": "codex"}))
    print("\nCOOKIES")
    for cookie in jar:
        print(f"{cookie.name}={cookie.value}; domain={cookie.domain}; path={cookie.path}; httponly={cookie.has_nonstandard_attr('HttpOnly')}")
    for path in ["", "login", "dashboard", "profile", "me", "home", "css/style.css"]:
        dump(f"GET /{path}", fetch(opener, path))


if __name__ == "__main__":
    main()
