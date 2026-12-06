#!/usr/bin/env python3
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin

import requests


BASE = "http://challenges.ringzer0ctf.com:10350/"


class LinkFormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.forms = []
        self._current_form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("a", "link", "script", "img"):
            key = "href" if tag in ("a", "link") else "src"
            if key in attrs:
                self.links.append((tag, urljoin(BASE, attrs[key])))
        if tag == "form":
            self._current_form = {"attrs": attrs, "inputs": []}
            self.forms.append(self._current_form)
        if tag in ("input", "button", "select", "textarea") and self._current_form is not None:
            self._current_form["inputs"].append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "form":
            self._current_form = None


def dump_response(name, response):
    print(f"=== {name} ===")
    print(f"url={response.url}")
    print(f"status={response.status_code}")
    for key, value in response.headers.items():
        print(f"header:{key}: {value}")
    print(f"cookies={response.cookies.get_dict()}")
    print("--- body first 4000 ---")
    text = response.text
    print(text[:4000])
    print("--- body stats ---")
    print(f"len={len(text)}")
    print(f"title={re.findall(r'<title[^>]*>(.*?)</title>', text, flags=re.I|re.S)}")


def main():
    session = requests.Session()
    session.headers.update({"User-Agent": "codex-ctf-recon/1.0"})
    response = session.get(BASE, timeout=15, allow_redirects=True)
    dump_response("GET /", response)
    parser = LinkFormParser()
    parser.feed(response.text)
    print("=== links ===")
    for item in parser.links:
        print(item)
    print("=== forms ===")
    for form in parser.forms:
        print(form)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
