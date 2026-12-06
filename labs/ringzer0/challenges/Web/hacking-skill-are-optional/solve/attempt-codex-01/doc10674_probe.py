#!/usr/bin/env python3
import re
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = Path(__file__).resolve().parent
OUT = BASE / "doc10674_probe"
OUT.mkdir(exist_ok=True)

URLS = [
    "https://ringzer0ctf.com/challenges/wu/297/?doc=10674",
    "https://r.jina.ai/http://r.jina.ai/http://https://ringzer0ctf.com/challenges/wu/297/?doc=10674",
    "https://r.jina.ai/http://r.jina.ai/http://http://ringzer0ctf.com/challenges/wu/297/?doc=10674",
]
for q in [
    '"Hacking skill are optional.pdf"',
    '"doc=10674"',
    '"challenges/wu/297/?doc=10674"',
    '"MusicLegend98" "Hacking skill are optional.pdf"',
]:
    URLS.append("https://r.jina.ai/http://r.jina.ai/http://https://www.google.com/search?q=" + quote(q))
    URLS.append("https://r.jina.ai/http://r.jina.ai/http://http://duckduckgo.com/html/?q=" + quote(q))


def get(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"})
    try:
        with urlopen(req, timeout=25) as r:
            return r.status, dict(r.headers), r.read()
    except HTTPError as e:
        return e.code, dict(e.headers), e.read()
    except URLError as e:
        return "ERR", {}, repr(e).encode()


def main():
    for i, url in enumerate(URLS):
        status, headers, data = get(url)
        path = OUT / f"{i:02d}.body"
        path.write_bytes(data)
        text = data.decode("utf-8", "replace")
        print(f"URL[{i}] status={status} bytes={len(data)} location={headers.get('Location') or headers.get('location')} saved={path}")
        for pat in [
            r"FLAG-[A-Za-z0-9]+",
            r"(?i).{0,100}(?:Hacking skill|optional|doc=10674|10674|MusicLegend98|APT|password|default|stolen|credentials|writeup).{0,220}",
            r"https?://[^\"'<>\\s]+",
        ]:
            seen = []
            for m in re.finditer(pat, text):
                s = re.sub(r"\\s+", " ", m.group(0)).strip()
                if s not in seen:
                    seen.append(s)
            for s in seen[:12]:
                print(" ", s[:600])


if __name__ == "__main__":
    main()
