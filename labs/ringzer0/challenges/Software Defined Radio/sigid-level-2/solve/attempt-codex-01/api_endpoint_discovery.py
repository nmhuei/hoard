#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request


SEEDS = [
    "https://ringzer0ctf.com/api",
    "https://ringzer0ctf.com/api/",
    "https://ringzer0ctf.com/home",
    "https://ringzer0ctf.com/challenges",
    "https://ringzer0ctf.com/profile/14785/sagefault",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-api-endpoint-discovery/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.geturl(), r.headers.get("content-type"), r.read().decode("utf-8", "replace")


def absolute(base, href):
    return urllib.parse.urljoin(base, html.unescape(href))


def interesting(text):
    pats = [
        r"/api/[A-Za-z0-9_?&=./-]+",
        r"/challenges/[A-Za-z0-9_?&=./-]+",
        r"/files/[A-Za-z0-9_?&=./-]+",
        r"/download[A-Za-z0-9_?&=./-]*",
        r"/d/[A-Za-z0-9_?&=./-]+",
        r"wu/[A-Za-z0-9_?&=./-]+",
        r"58196f3e73a495996056d98ba70f230e",
        r"SigID.{0,80}",
        r"writeup.{0,80}",
    ]
    hits = []
    for pat in pats:
        hits.extend(re.findall(pat, text, re.I))
    for h in sorted(set(hits)):
        print("HIT", h[:300])


def main():
    to_fetch = list(SEEDS)
    seen = set()
    for url in list(to_fetch):
        if url in seen:
            continue
        seen.add(url)
        print(f"=== FETCH {url}")
        try:
            final, ctype, body = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        print("FINAL", final, "TYPE", ctype, "LEN", len(body))
        interesting(body)
        for href in re.findall(r'(?:src|href)=["\\\']([^"\\\']+)["\\\']', body, re.I):
            full = absolute(final, href)
            if any(x in full for x in ["/js/", "/css/", "api", "challenge", "download", "files"]):
                if full not in seen and len(to_fetch) < 40:
                    to_fetch.append(full)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
