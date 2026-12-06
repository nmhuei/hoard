#!/usr/bin/env python3
import re
from urllib.parse import urljoin, urlparse

import requests

BASE = "http://chal2.teagod.tech:3000/"
COMMON = [
    "/",
    "/login",
    "/register",
    "/logout",
    "/robots.txt",
    "/sitemap.xml",
    "/static/",
    "/api",
    "/api/",
    "/admin",
    "/submit",
    "/novel",
    "/novels",
    "/works",
    "/articles",
    "/comments",
]


def summarize(resp):
    ctype = resp.headers.get("content-type", "")
    text = resp.text if "text" in ctype or "json" in ctype or not ctype else ""
    title = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    if m:
        title = re.sub(r"\s+", " ", m.group(1)).strip()
    links = sorted(set(re.findall(r"""(?:href|src|action)=["']([^"'#]+)""", text, re.I)))
    forms = len(re.findall(r"<form\b", text, re.I))
    return title, forms, links[:50], text[:600].replace("\n", "\\n")


def main():
    s = requests.Session()
    seen = set()
    queue = [urljoin(BASE, p) for p in COMMON]
    for url in list(queue):
        if url in seen:
            continue
        seen.add(url)
        try:
            r = s.get(url, timeout=8, allow_redirects=False)
        except Exception as e:
            print(f"ERR {url} {e}")
            continue
        title, forms, links, snippet = summarize(r)
        print(f"\n=== {r.status_code} {url} ===")
        print(f"ctype={r.headers.get('content-type','')} location={r.headers.get('location','')} title={title!r} forms={forms}")
        print(f"set-cookie={r.headers.get('set-cookie','')}")
        print(f"snippet={snippet}")
        print("links/actions:")
        for link in links:
            absu = urljoin(url, link)
            print(f"  {link} -> {absu}")
            if urlparse(absu).netloc == urlparse(BASE).netloc and absu not in seen and len(queue) < 80:
                queue.append(absu)


if __name__ == "__main__":
    main()
