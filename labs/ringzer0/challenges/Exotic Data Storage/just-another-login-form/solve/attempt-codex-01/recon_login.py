#!/usr/bin/env python3
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin

import requests

BASE = "http://challenges.ringzer0ctf.com:10124/"


class FormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = []
        self._form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self._form = {"attrs": attrs, "inputs": []}
        elif self._form is not None and tag in {"input", "button", "textarea", "select"}:
            self._form["inputs"].append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "form" and self._form is not None:
            self.forms.append(self._form)
            self._form = None


def show_response(label, resp):
    print(f"=== {label} ===")
    print(f"url: {resp.url}")
    print(f"status: {resp.status_code}")
    print(f"headers: {dict(resp.headers)}")
    print(f"cookies: {resp.cookies.get_dict()}")
    text = resp.text
    print(f"body_len: {len(text)}")
    print(text[:3000])
    print()


def main():
    s = requests.Session()
    r = s.get(BASE, timeout=10)
    show_response("GET /", r)

    p = FormParser()
    p.feed(r.text)
    print("=== forms ===")
    for i, form in enumerate(p.forms):
        print(i, form)
    print()

    urls = sorted(set(re.findall(r"""(?:href|src)=["']([^"']+)""", r.text, re.I)))
    print("=== links ===")
    for u in urls:
        print(urljoin(BASE, u))
    print()

    # Benign probes: expected field names plus deliberately wrong credentials.
    candidates = [
        {"username": "test", "password": "test"},
        {"user": "test", "pass": "test"},
        {"login": "test", "password": "test"},
    ]
    action = BASE
    method = "post"
    if p.forms:
        attrs = p.forms[0]["attrs"]
        action = urljoin(BASE, attrs.get("action", ""))
        method = attrs.get("method", "get").lower()
    print(f"=== chosen action {method.upper()} {action} ===")
    for data in candidates:
        if method == "get":
            resp = s.get(action, params=data, timeout=10)
        else:
            resp = s.post(action, data=data, timeout=10)
        show_response(f"{method.upper()} {data}", resp)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
