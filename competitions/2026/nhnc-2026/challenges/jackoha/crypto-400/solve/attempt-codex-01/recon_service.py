#!/usr/bin/env python3
import html.parser
import sys
import urllib.parse
import urllib.request

BASE = "http://chal4.teagod.tech:6767/"


class LinkFormParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.forms = []
        self._form = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"a", "link", "script", "img"}:
            key = "href" if tag in {"a", "link"} else "src"
            if attrs.get(key):
                self.links.append((tag, urllib.parse.urljoin(BASE, attrs[key])))
        if tag == "form":
            self._form = {"method": attrs.get("method", "get"), "action": urllib.parse.urljoin(BASE, attrs.get("action", "")), "inputs": []}
            self.forms.append(self._form)
        if tag in {"input", "textarea", "button"} and self._form is not None:
            self._form["inputs"].append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "form":
            self._form = None


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "codex-ctf-recon/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        body = r.read()
        headers = dict(r.headers.items())
        return r.status, headers, body


def main():
    status, headers, body = fetch(BASE)
    print(f"URL {BASE}")
    print(f"STATUS {status}")
    print("HEADERS")
    for k, v in sorted(headers.items()):
        print(f"{k}: {v}")
    print(f"BODY_LEN {len(body)}")
    text = body.decode("utf-8", errors="replace")
    print("BODY_PREVIEW_START")
    print(text[:5000])
    print("BODY_PREVIEW_END")
    parser = LinkFormParser()
    parser.feed(text)
    print("LINKS")
    for tag, link in parser.links:
        print(f"{tag} {link}")
    print("FORMS")
    for form in parser.forms:
        print(form)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR {type(e).__name__}: {e}", file=sys.stderr)
        raise
