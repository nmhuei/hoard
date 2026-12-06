#!/usr/bin/env python3
import difflib
import http.client
from urllib.parse import urlparse

BASE = "http://challenges.ringzer0ctf.com:10085/"


def fetch(headers):
    p = urlparse(BASE)
    c = http.client.HTTPConnection(p.hostname, p.port, timeout=10)
    c.request("GET", "/", headers=headers)
    r = c.getresponse()
    b = r.read().decode("utf-8", "replace")
    c.close()
    return b


def main():
    cases = {
        "plain": {},
        "fb_ua": {"User-Agent": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)"},
        "fb_ref": {"Referer": "https://www.facebook.com/"},
        "fb_both": {
            "User-Agent": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)",
            "Referer": "https://www.facebook.com/",
            "X-Forwarded-For": "31.13.115.1",
        },
        "curl_ipv6": {"User-Agent": "facebookcatalog/1.0"},
    }
    pages = {name: fetch(headers) for name, headers in cases.items()}
    for name, body in pages.items():
        print(f"=== {name} ===")
        print(body)
    print("=== diff plain vs fb_both ===")
    print("".join(difflib.unified_diff(pages["plain"].splitlines(True), pages["fb_both"].splitlines(True))))


if __name__ == "__main__":
    main()
