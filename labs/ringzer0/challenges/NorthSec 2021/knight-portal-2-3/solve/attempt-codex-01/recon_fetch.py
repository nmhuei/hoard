#!/usr/bin/env python3
import base64
import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin

import requests


BASE = "http://challenges.ringzer0ctf.com:10351/"


class Parser(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base = base
        self.links = []
        self.forms = []
        self.current_form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("a", "link", "script", "img"):
            key = "href" if tag in ("a", "link") else "src"
            if key in attrs:
                self.links.append((tag, urljoin(self.base, attrs[key])))
        if tag == "form":
            self.current_form = {"attrs": attrs, "inputs": []}
            self.forms.append(self.current_form)
        if tag in ("input", "button", "select", "textarea") and self.current_form is not None:
            self.current_form["inputs"].append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "form":
            self.current_form = None


def decode_jwt(token):
    parts = token.split(".")
    out = []
    for part in parts[:2]:
        padded = part + "=" * (-len(part) % 4)
        out.append(json.loads(base64.urlsafe_b64decode(padded)))
    return out


def dump(name, response):
    print(f"=== {name} ===")
    print(f"url={response.url}")
    print(f"status={response.status_code}")
    for key, value in response.headers.items():
        print(f"header:{key}: {value}")
    auth = response.headers.get("Authorization", "")
    if auth.startswith("Bearer "):
        token = auth.split(" ", 1)[1]
        print(f"jwt_decoded={decode_jwt(token)}")
    print(f"cookies={response.cookies.get_dict()}")
    print("--- body first 5000 ---")
    print(response.text[:5000])
    print("--- body stats ---")
    print(f"len={len(response.text)}")
    print(f"title={re.findall(r'<title[^>]*>(.*?)</title>', response.text, flags=re.I|re.S)}")
    parser = Parser(response.url)
    parser.feed(response.text)
    print("links=")
    for link in parser.links:
        print(link)
    print("forms=")
    for form in parser.forms:
        print(form)


def main():
    session = requests.Session()
    session.headers.update({"User-Agent": "codex-ctf-recon/2.0"})
    for path in ("", "login", "admin", "dashboard", "flag", "robots.txt", ".well-known/jwks.json"):
        try:
            response = session.get(urljoin(BASE, path), timeout=15, allow_redirects=True)
            dump(f"GET /{path}", response)
        except Exception as exc:
            print(f"ERROR path={path!r}: {exc!r}")


if __name__ == "__main__":
    main()
