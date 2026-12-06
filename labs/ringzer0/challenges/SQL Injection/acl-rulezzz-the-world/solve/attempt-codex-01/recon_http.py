#!/usr/bin/env python3
import re
import sys
from http.cookiejar import CookieJar
from urllib.parse import urljoin
from urllib.request import HTTPCookieProcessor, Request, build_opener

BASE = "http://challenges.ringzer0ctf.com:10002/"


class Response:
    def __init__(self, url, status, headers, body):
        self.url = url
        self.status_code = status
        self.headers = headers
        self.text = body.decode("utf-8", "replace")


def fetch(opener, url):
    req = Request(url, headers={"User-Agent": "ctf-recon/attempt-codex-01"})
    with opener.open(req, timeout=10) as resp:
        return Response(resp.geturl(), resp.status, dict(resp.headers.items()), resp.read())


def dump(label, resp):
    print(f"=== {label} ===")
    print(f"URL: {resp.url}")
    print(f"STATUS: {resp.status_code}")
    print("HEADERS:")
    for key, value in resp.headers.items():
        if key.lower() in {"server", "set-cookie", "location", "content-type"}:
            print(f"  {key}: {value}")
    text = resp.text
    print(f"BODY-LEN: {len(text)}")
    print(text[:3000])
    print()


def main():
    opener = build_opener(HTTPCookieProcessor(CookieJar()))
    r = fetch(opener, BASE)
    dump("GET /", r)

    forms = re.findall(r"(?is)<form\b.*?</form>", r.text)
    for i, form in enumerate(forms):
        print(f"--- FORM {i} ---")
        print(form[:2000])
    links = sorted(set(re.findall(r'''(?i)href=["']([^"']+)''', r.text)))
    for link in links:
        print("LINK", urljoin(BASE, link))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
