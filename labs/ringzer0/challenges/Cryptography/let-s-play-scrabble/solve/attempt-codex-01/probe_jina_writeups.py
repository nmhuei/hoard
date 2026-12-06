#!/usr/bin/env python3
import re
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

OUT = Path(__file__).resolve().parent / "jina_writeup_probe"
OUT.mkdir(exist_ok=True)

WRITEUPS = [
    ("mbergeron", "10163", "ch300.py"),
    ("dysleixa", "10176", "dysleixa_300.py"),
    ("Towel", "10476", "Lets_Play_Scrabble_Towel.pdf"),
    ("minektur", "12352", "Writeup-300-Scrabble.pdf"),
]

URLS = []
for user, doc, name in WRITEUPS:
    target_https = f"https://ringzer0ctf.com/challenges/wu/300/?doc={doc}"
    target_http = f"http://ringzer0ctf.com/challenges/wu/300/?doc={doc}"
    URLS += [
        ("direct-" + user, target_https),
        ("jina-https-" + user, "https://r.jina.ai/http://r.jina.ai/http://" + target_https),
        ("jina-http-" + user, "https://r.jina.ai/http://r.jina.ai/http://" + target_http),
    ]
    for q in [
        f'"{name}"',
        f'"doc={doc}"',
        f'"challenges/wu/300/?doc={doc}"',
        f'"{user}" "{name}"',
        f'"Let\\\'s Play Scrabble" "{name}"',
    ]:
        URLS.append(("search-google-" + user, "https://r.jina.ai/http://r.jina.ai/http://https://www.google.com/search?q=" + quote(q)))
        URLS.append(("search-ddg-" + user, "https://r.jina.ai/http://r.jina.ai/http://http://duckduckgo.com/html/?q=" + quote(q)))


def fetch(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"})
    try:
        with urlopen(req, timeout=25) as r:
            return r.status, dict(r.headers), r.read()
    except HTTPError as e:
        return e.code, dict(e.headers), e.read()
    except URLError as e:
        return "ERR", {}, repr(e).encode()


def main():
    for i, (label, url) in enumerate(URLS):
        status, headers, body = fetch(url)
        path = OUT / f"{i:02d}_{re.sub(r'[^A-Za-z0-9_.-]+', '_', label)[:40]}.body"
        path.write_bytes(body)
        text = body.decode("utf-8", "replace")
        print(f"[{i:02d}] {label} status={status} bytes={len(body)} saved={path.name}")
        for pat in [
            r"FLAG-[A-Za-z0-9]+",
            r"(?i).{0,80}(?:scrabble|ch300|doc=|FLAG-|score|tile|word|rack|cipher|decrypt|download|login).{0,220}",
            r"https?://[^\"'<>\s]+",
        ]:
            seen = []
            for m in re.finditer(pat, text):
                s = re.sub(r"\s+", " ", m.group(0)).strip()
                if s not in seen:
                    seen.append(s)
            for s in seen[:8]:
                print(" ", s[:500])


if __name__ == "__main__":
    main()
