#!/usr/bin/env python3
from html.parser import HTMLParser
from urllib.parse import urljoin
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "http://tpe.chal2.teagod.tech:8002/"
PATHS = [
    "",
    "robots.txt",
    "sitemap.xml",
    "chal.zip",
    "source",
    "src",
    "static/",
    "assets/",
    "login",
    "admin",
]


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src", "action"):
            if key in attrs:
                self.links.append((tag, key, attrs[key]))


def fetch(url):
    req = Request(url, headers={"User-Agent": "codex-ctf-recon/1.0"})
    try:
        with urlopen(req, timeout=8) as resp:
            body = resp.read(200_000)
            return resp.status, dict(resp.headers), body
    except HTTPError as e:
        body = e.read(20_000)
        return e.code, dict(e.headers), body
    except URLError as e:
        return "ERR", {}, str(e).encode()


def main():
    seen = set()
    for path in PATHS:
        url = urljoin(BASE, path)
        if url in seen:
            continue
        seen.add(url)
        status, headers, body = fetch(url)
        ctype = headers.get("Content-Type", "")
        print(f"\n=== {url} ===")
        print(f"status={status} content-type={ctype} length={len(body)}")
        text = body.decode("utf-8", "replace")
        print(text[:1200])
        if "html" in ctype or b"<html" in body[:1000].lower():
            parser = LinkParser()
            parser.feed(text)
            for tag, key, value in parser.links:
                print(f"LINK {tag}.{key} -> {value} => {urljoin(url, value)}")


if __name__ == "__main__":
    main()
