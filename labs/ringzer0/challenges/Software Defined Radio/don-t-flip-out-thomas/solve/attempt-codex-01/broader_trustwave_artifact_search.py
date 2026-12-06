#!/usr/bin/env python3
import os
import re
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(__file__), "broader_trustwave_search")
QUERIES = [
    '"The aliens capabilities have advanced"',
    '"The aliens\' capabilities have advanced"',
    '"improve the reliability of their transmissions"',
    '"Trustwave CTF 2020" "sdr-challenge3"',
    '"Trustwave CTF 2020" "sdr-challenge"',
    '"sdr-challenge3.cfile" -radionugget',
    '"sdr-challenge3" "FLAG-"',
    '"Don\'t flip out, Thomas" -radionugget',
]
ENDPOINTS = [
    ("bing", "https://r.jina.ai/http://r.jina.ai/http://www.bing.com/search?q={q}"),
    ("google", "https://r.jina.ai/http://r.jina.ai/http://www.google.com/search?q={q}"),
    ("duck", "https://r.jina.ai/http://r.jina.ai/http://duckduckgo.com/html/?q={q}"),
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-broader-artifact-search/1.0"})
    with urllib.request.urlopen(req, timeout=18) as r:
        return r.geturl(), r.headers.get_content_type(), r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    for idx, query in enumerate(QUERIES):
        for engine, tmpl in ENDPOINTS:
            url = tmpl.format(q=urllib.parse.quote(query))
            try:
                final, ctype, data = fetch(url)
            except Exception as exc:
                print(f"ERR {engine} {query}: {exc}")
                continue
            path = os.path.join(OUT, f"{idx:02d}_{engine}.body")
            with open(path, "wb") as f:
                f.write(data)
            text = data.decode("utf-8", "replace")
            hits = []
            for m in re.finditer(r"https?://[^\s)\]]+", text):
                u = m.group(0).rstrip(".,)")
                if any(k in u.lower() for k in ["radionugget", "ringzer0", "github", "gitlab", "ctftime", "trustwave", "sdr"]):
                    hits.append(u)
            flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_-]+", text)))
            terms = [t for t in ["sdr-challenge3", "6a265b9d", "Don", "Thomas", "FLAG-"] if t.lower() in text.lower()]
            print(f"FETCH {idx:02d} {engine} {query!r} -> {ctype} {len(data)} terms={terms} flags={flags} file={path}")
            for u in sorted(set(hits))[:12]:
                print("HIT", u)


if __name__ == "__main__":
    main()
