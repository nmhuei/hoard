#!/usr/bin/env python3
import json
import os
import re
import urllib.parse
import urllib.request

BASE = "https://www.radionugget.com"
OUT = os.path.join(os.path.dirname(__file__), "work", "radionugget_source")
ARTICLE = os.path.join(
    os.path.dirname(__file__),
    "work",
    "probe_sources",
    "https_www.radionugget.com_en_blog_onandoff.body",
)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save_url(url):
    final, ctype, body = fetch(url)
    name = re.sub(r"[^A-Za-z0-9_.-]+", "_", urllib.parse.urlparse(final).path.strip("/") or "root")
    if len(name) > 180:
        name = name[:180]
    path = os.path.join(OUT, name + ".body")
    open(path, "wb").write(body)
    print("FETCH", final, ctype, len(body), path)
    return body.decode("utf-8", "replace")


def main():
    os.makedirs(OUT, exist_ok=True)
    html = open(ARTICLE, "r", encoding="utf-8", errors="replace").read()
    urls = set()
    for m in re.finditer(r'<script[^>]+src=["\']([^"\']+)["\']', html):
        urls.add(urllib.parse.urljoin(BASE, m.group(1)))
    for m in re.finditer(r'href=["\']([^"\']+\.js[^"\']*)["\']', html):
        urls.add(urllib.parse.urljoin(BASE, m.group(1)))
    for m in re.finditer(r'["\']([^"\']*_next/data/[^"\']+)["\']', html):
        urls.add(urllib.parse.urljoin(BASE, m.group(1)))
    build = re.search(r'"buildId":"([^"]+)"', html) or re.search(r'buildId"\s*:\s*"([^"]+)"', html)
    if build:
        urls.add(f"{BASE}/_next/data/{build.group(1)}/en/blog/onandoff.json")
    print("URLS", len(urls))
    all_text = []
    for url in sorted(urls):
        try:
            text = save_url(url)
        except Exception as e:
            print("ERR", url, repr(e))
            continue
        all_text.append((url, text))
    needles = ["FLAG", "sdr-challenge1", "47fa32", "Pause", "alien", "onandoff", "You Turn"]
    for url, text in all_text:
        for n in needles:
            idx = text.lower().find(n.lower())
            if idx >= 0:
                print("HIT", n, url)
                print(text[max(0, idx - 500):idx + 1000])
                break


if __name__ == "__main__":
    main()
