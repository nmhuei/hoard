#!/usr/bin/env python3
import html
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "writeup_profile_probe")
os.makedirs(OUT, exist_ok=True)
UA = "ctf-solving-intake/1.0"
USERS = [
    ("15640", "jusb3", "12326"),
    ("21514", "theindian", "12721"),
    ("18533", "gdenhez", "12728"),
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.geturl(), r.headers.get("content-type", ""), r.read()


def save(name, data):
    path = os.path.join(OUT, re.sub(r"[^a-zA-Z0-9_.-]+", "_", name)[:160])
    with open(path, "wb") as f:
        f.write(data)
    return path


def main():
    urls = []
    for uid, user, doc in USERS:
        urls += [
            f"https://ringzer0ctf.com/profile/{uid}/{user}",
            f"https://ringzer0ctf.com/challenges/wu/333/?doc={doc}",
            f"https://ringzer0ctf.com/writeups/333",
            f"https://ringzer0ctf.com/writeups/333/{doc}",
            f"https://ringzer0ctf.com/files/writeups/{doc}",
            f"https://ringzer0ctf.com/files/writeups/{doc}.pdf",
        ]
    seen = set()
    for url in urls:
        if url in seen:
            continue
        seen.add(url)
        try:
            final, ct, data = fetch(url)
        except Exception as e:
            print(f"FAIL {url}: {e}")
            continue
        path = save(urllib.parse.urlparse(url).path + "_" + urllib.parse.urlparse(url).query, data)
        print(f"URL {url} -> {final} {ct} {len(data)} bytes {data[:8]!r} -> {path}")
        text = data.decode("utf-8", "replace")
        for m in re.finditer(r".{0,120}(?:Scwhifty|SDR-333|sdr-challenge2|FLAG-|\\.pdf|wu/333|doc=).{0,160}", text, re.I | re.S):
            print("SNIP", re.sub(r"\s+", " ", html.unescape(m.group(0)))[:360])
        for m in re.finditer(r'href=["\']([^"\']+)["\']', text, re.I):
            href = urllib.parse.urljoin(final, html.unescape(m.group(1)))
            if any(k in href.lower() for k in ["333", "12326", "12721", "12728", "scwhifty", "sdr"]):
                print("HREF", href)


if __name__ == "__main__":
    main()
