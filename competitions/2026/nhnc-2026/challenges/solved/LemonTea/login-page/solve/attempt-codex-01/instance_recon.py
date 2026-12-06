#!/usr/bin/env python3
from html.parser import HTMLParser
from urllib.parse import urljoin, urlencode
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError, URLError
from http.cookiejar import CookieJar

BASE = "http://cfddacd1a5e84b70b8b04d12aebd44290.chal2.teagod.tech:8002/"
PATHS = [
    "",
    "robots.txt",
    "sitemap.xml",
    "login",
    "admin",
    "register",
    "logout",
    "flag",
    "api",
    "api/",
    "static/",
    "assets/",
    "css/",
    "js/",
    "src",
    "source",
    ".git/HEAD",
    "chal.zip",
]


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.forms = []
        self.current_form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src", "action"):
            if key in attrs:
                self.links.append((tag, key, attrs[key]))
        if tag == "form":
            self.current_form = {"attrs": attrs, "inputs": []}
            self.forms.append(self.current_form)
        elif self.current_form is not None and tag in ("input", "textarea", "button"):
            self.current_form["inputs"].append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "form":
            self.current_form = None


def fetch(opener, url, method="GET", data=None, extra_headers=None):
    headers = {"User-Agent": "codex-ctf-app-recon/1.0"}
    if extra_headers:
        headers.update(extra_headers)
    body = None if data is None else urlencode(data).encode()
    req = Request(url, data=body, headers=headers, method=method)
    try:
        with opener.open(req, timeout=10) as resp:
            return resp.geturl(), resp.status, dict(resp.headers), resp.read(500_000)
    except HTTPError as e:
        return e.geturl(), e.code, dict(e.headers), e.read(100_000)
    except URLError as e:
        return url, "ERR", {}, str(e).encode()


def show(label, url, status, headers, body):
    ctype = headers.get("Content-Type", "")
    print(f"\n=== {label} {url} ===")
    print(f"status={status} final_url={url} content-type={ctype} length={len(body)}")
    text = body.decode("utf-8", "replace")
    print(text[:3000])
    parser = LinkParser()
    if "html" in ctype or b"<html" in body[:2000].lower():
        parser.feed(text)
        for item in parser.links:
            print(f"LINK {item[0]}.{item[1]} -> {item[2]} => {urljoin(url, item[2])}")
        for form in parser.forms:
            print(f"FORM {form!r}")


def main():
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    for path in PATHS:
        url = urljoin(BASE, path)
        final, status, headers, body = fetch(opener, url)
        show(path or "/", final, status, headers, body)


if __name__ == "__main__":
    main()
