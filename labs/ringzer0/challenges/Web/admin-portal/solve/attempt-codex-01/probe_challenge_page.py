#!/usr/bin/env python3
import html.parser
import re
import urllib.parse
import urllib.request

URL = "https://ringzer0ctf.com/challenges/104"

class FormParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.forms = []
        self.current = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self.current = {"attrs": attrs, "inputs": []}
        elif tag in ("input", "button", "select", "textarea") and self.current is not None:
            self.current["inputs"].append((tag, attrs))
    def handle_endtag(self, tag):
        if tag == "form" and self.current is not None:
            self.forms.append(self.current)
            self.current = None

def fetch(method="GET", data=None):
    body = None
    headers = {"User-Agent": "ctf-recon-codex/1.0"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(URL, data=body, method=method, headers=headers)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    resp = opener.open(req, timeout=20)
    text = resp.read().decode("utf-8", "replace")
    return resp.geturl(), resp.status, dict(resp.headers), text

final_url, status, headers, text = fetch()
print(f"GET final_url={final_url} status={status} bytes={len(text)}")
print("title=", re.search(r"<title>(.*?)</title>", text, re.I | re.S).group(1).strip() if re.search(r"<title>(.*?)</title>", text, re.I | re.S) else "")
print("contains_login=", "Website Login" in text or "/login" in final_url)
print("contains_flag=", bool(re.search(r"FLAG-[A-Za-z0-9_-]+", text)))
parser = FormParser()
parser.feed(text)
print("forms=", parser.forms)
print("snippet=")
plain = re.sub(r"<[^>]+>", " ", text)
plain = re.sub(r"\s+", " ", plain)
print(plain[:2000])
