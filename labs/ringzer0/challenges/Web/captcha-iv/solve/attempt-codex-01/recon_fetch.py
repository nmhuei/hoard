#!/usr/bin/env python3
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
import json
import re
import sys

import requests


BASE = "http://challenges.ringzer0ctf.com:10324/"
OUT = Path(__file__).resolve().parent / "recon"
OUT.mkdir(exist_ok=True)


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = []
        self.images = []
        self.scripts = []
        self.links = []
        self._current_form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self._current_form = {"attrs": attrs, "inputs": []}
            self.forms.append(self._current_form)
        elif tag == "input" and self._current_form is not None:
            self._current_form["inputs"].append(attrs)
        elif tag == "img":
            self.images.append(attrs)
        elif tag == "script" and "src" in attrs:
            self.scripts.append(attrs)
        elif tag == "link" and "href" in attrs:
            self.links.append(attrs)

    def handle_endtag(self, tag):
        if tag == "form":
            self._current_form = None


def save_response(name, resp):
    (OUT / f"{name}.headers.json").write_text(
        json.dumps(dict(resp.headers), indent=2, sort_keys=True), encoding="utf-8"
    )
    (OUT / f"{name}.body.bin").write_bytes(resp.content)
    text = resp.text if "text" in resp.headers.get("content-type", "") or b"<" in resp.content[:200] else ""
    if text:
        (OUT / f"{name}.body.txt").write_text(text, encoding="utf-8", errors="replace")


def main():
    nonce = sys.argv[1] if len(sys.argv) > 1 else "NONCE-MISSING"
    s = requests.Session()
    resp = s.get(BASE, timeout=15)
    save_response("index", resp)

    parser = Parser()
    parser.feed(resp.text)
    summary = {
        "nonce": nonce,
        "status": resp.status_code,
        "url": resp.url,
        "cookies": s.cookies.get_dict(),
        "forms": parser.forms,
        "images": parser.images,
        "scripts": parser.scripts,
        "links": parser.links,
        "flag_like": re.findall(r"FLAG-[A-Za-z0-9_{}\\-]+", resp.text),
    }

    resources = []
    for i, img in enumerate(parser.images):
        src = img.get("src")
        if not src:
            continue
        url = urljoin(resp.url, src)
        r = s.get(url, timeout=15)
        name = f"image_{i}"
        save_response(name, r)
        resources.append({"kind": "img", "src": src, "url": url, "status": r.status_code, "content_type": r.headers.get("content-type"), "bytes": len(r.content)})

    for i, script in enumerate(parser.scripts):
        src = script.get("src")
        if not src:
            continue
        url = urljoin(resp.url, src)
        r = s.get(url, timeout=15)
        name = f"script_{i}"
        save_response(name, r)
        resources.append({"kind": "script", "src": src, "url": url, "status": r.status_code, "content_type": r.headers.get("content-type"), "bytes": len(r.content)})

    summary["resources"] = resources
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
