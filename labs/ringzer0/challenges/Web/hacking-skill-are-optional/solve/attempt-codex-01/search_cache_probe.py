#!/usr/bin/env python3
import re
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = Path(__file__).resolve().parent
OUT = BASE / "search_cache_probe"
OUT.mkdir(exist_ok=True)

QUERIES = [
    '"63% of data breaches involve weak default or stolen passwords"',
    '"63-of-data-breaches-involve-weak-default-or-stolen-passwords"',
    '"Want to become an APT group" "No need to learn hacking"',
    '"itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords"',
]

URLS = []
for q in QUERIES:
    URLS += [
        "https://duckduckgo.com/html/?q=" + quote(q),
        "https://r.jina.ai/http://r.jina.ai/http://http://duckduckgo.com/html/?q=" + quote(q),
        "https://r.jina.ai/http://r.jina.ai/http://https://www.google.com/search?q=" + quote(q),
    ]

TARGETS = [
    "https://r.jina.ai/http://r.jina.ai/http://https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords",
    "https://r.jina.ai/http://r.jina.ai/http://http://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords",
]
URLS += TARGETS


def get(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(req, timeout=25) as r:
            return r.status, r.read()
    except HTTPError as e:
        return e.code, e.read()
    except URLError as e:
        return "ERR", repr(e).encode()


def main():
    for i, url in enumerate(URLS):
        status, data = get(url)
        path = OUT / f"{i:02d}.txt"
        path.write_bytes(data)
        text = data.decode("utf-8", "replace")
        hits = []
        for pat in [
            r"(?i).{0,100}(?:63%|63 percent|default|stolen|password|credential|APT group|No need to learn hacking|itgovernance).{0,220}",
            r"FLAG-[A-Za-z0-9]+",
            r"https?://[^\"'<>\\s]+",
        ]:
            for m in re.finditer(pat, text):
                s = re.sub(r"\\s+", " ", m.group(0)).strip()
                if s not in hits:
                    hits.append(s)
                if len(hits) >= 12:
                    break
        print(f"URL[{i}] status={status} bytes={len(data)} saved={path}")
        for h in hits[:12]:
            print(" ", h[:500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
