#!/usr/bin/env python3
from html.parser import HTMLParser
from urllib.parse import urljoin, urlencode
import os
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError
from http.cookiejar import CookieJar

BASE = "http://tpe.chal2.teagod.tech:8002/"


class FormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self.current = {"attrs": attrs, "inputs": []}
            self.forms.append(self.current)
        elif self.current is not None and tag in ("input", "button"):
            self.current["inputs"].append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "form":
            self.current = None


def request(opener, url, data=None):
    headers = {"User-Agent": "codex-ctf-instancer/1.0"}
    body = None if data is None else urlencode(data).encode()
    req = Request(url, data=body, headers=headers)
    try:
        with opener.open(req, timeout=20) as resp:
            return resp.geturl(), resp.status, dict(resp.headers), resp.read()
    except HTTPError as e:
        return e.geturl(), e.code, dict(e.headers), e.read()


def main():
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    url, status, headers, body = request(opener, BASE)
    text = body.decode("utf-8", "replace")
    print(f"ROOT url={url} status={status} length={len(body)}")
    print(text)
    parser = FormParser()
    parser.feed(text)
    print(f"FORMS={parser.forms!r}")
    if not parser.forms:
        return
    form = parser.forms[0]
    action = urljoin(BASE, form["attrs"].get("action", ""))
    method = form["attrs"].get("method", "get").lower()
    data = {}
    for _tag, attrs in form["inputs"]:
        name = attrs.get("name")
        if name:
            data[name] = attrs.get("value", "")
    if "token" in data:
        data["token"] = os.environ.get("CTFD_TOKEN", "")
    if method != "post":
        print(f"Not submitting non-POST form: method={method} action={action} data={data!r}")
        return
    url, status, headers, body = request(opener, action, data)
    text = body.decode("utf-8", "replace")
    print(f"CREATE url={url} status={status} length={len(body)}")
    print(text)


if __name__ == "__main__":
    main()
