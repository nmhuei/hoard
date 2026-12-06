#!/usr/bin/env python3
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
import json
import re

import requests


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "forms"
OUT.mkdir(exist_ok=True)


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = []
        self.images = []
        self.scripts = []
        self.text_parts = []
        self._form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self._form = {"attrs": attrs, "inputs": [], "buttons": []}
            self.forms.append(self._form)
        elif tag == "input":
            if self._form is not None:
                self._form["inputs"].append(attrs)
        elif tag == "button":
            if self._form is not None:
                self._form["buttons"].append(attrs)
        elif tag == "img":
            self.images.append(attrs)
        elif tag == "script":
            self.scripts.append(attrs)

    def handle_data(self, data):
        data = " ".join(data.split())
        if data:
            self.text_parts.append(data)

    def handle_endtag(self, tag):
        if tag == "form":
            self._form = None


def dump(name, resp):
    (OUT / f"{name}.html").write_text(resp.text, encoding="utf-8", errors="replace")
    (OUT / f"{name}.headers.json").write_text(json.dumps(dict(resp.headers), indent=2, sort_keys=True), encoding="utf-8")


def main():
    s = requests.Session()
    summary = []
    for form_id in range(1, 5):
        path = f"form{form_id}.php"
        resp = s.get(urljoin(BASE, path), timeout=15)
        dump(f"form{form_id}", resp)
        parser = Parser()
        parser.feed(resp.text)
        item = {
            "path": path,
            "status": resp.status_code,
            "url": resp.url,
            "cookies": s.cookies.get_dict(),
            "forms": parser.forms,
            "images": parser.images,
            "scripts": parser.scripts,
            "text": parser.text_parts,
            "flag_like": re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", resp.text),
        }
        summary.append(item)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
