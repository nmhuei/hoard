#!/usr/bin/env python3
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import quote_plus, unquote, urlparse, parse_qs
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

OUT = Path(__file__).resolve().parent
UA = "Mozilla/5.0 captcha-i-writeup-search/1.0"
QUERIES = [
    '"Captcha I" "RingZer0" "FLAG-"',
    '"Captcha I" "RingZer0 CTF" writeup',
    '"captchabroken.php" "RingZer0"',
    '"challenges.ringzer0ctf.com:10138"',
    '"R&D Internal Captcha Testing" "Captcha I"',
]


def fetch(url, timeout=20):
    req = Request(url, headers={"User-Agent": UA, "Accept": "text/html,text/plain,*/*"})
    try:
        with urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.geturl(), dict(resp.headers), resp.read()
    except HTTPError as e:
        return e.code, e.geturl(), dict(e.headers), e.read()
    except URLError as e:
        return 0, url, {}, str(e).encode()


def search_ddg(q):
    url = "https://duckduckgo.com/html/?q=" + quote_plus(q)
    status, final, headers, raw = fetch(url)
    text = raw.decode("utf-8", "replace")
    links = []
    for href in re.findall(r'href="([^"]+)"', text):
        href = unescape(href)
        if "uddg=" in href:
            target = parse_qs(urlparse(href).query).get("uddg", [""])[0]
            href = unquote(target)
        if href.startswith("http") and "duckduckgo.com" not in href:
            links.append(href)
    return status, final, raw, links


def main():
    candidates = []
    for i, q in enumerate(QUERIES, 1):
        status, final, raw, links = search_ddg(q)
        (OUT / f"ddg_search_{i}.html").write_bytes(raw)
        print(f"\n== query {i}: {q} status={status} links={len(links)} ==")
        for link in links[:10]:
            print(link)
            if any(s in link.lower() for s in ["ringzer0", "github", "writeup", "ctf", "blog"]):
                candidates.append(link)

    seen = set()
    flags = set()
    for idx, url in enumerate(candidates[:20], 1):
        if url in seen:
            continue
        seen.add(url)
        status, final, headers, raw = fetch(url)
        name = f"search_result_{idx}.body"
        (OUT / name).write_bytes(raw)
        text = raw.decode("utf-8", "replace")
        found = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_{}./+=:-]+", text)))
        flags.update(found)
        markers = [m for m in ["Captcha I", "captchabroken", "10138", "R&D Internal Captcha", "FLAG-"] if m.lower() in text.lower()]
        print(f"\nFETCH {idx}: status={status} final={final} len={len(raw)} markers={markers} flags={found} saved={name}")
        print(re.sub(r"\\s+", " ", re.sub(r"<[^>]+>", " ", text))[:500])
    print("\nALL_FLAGS:", " ".join(sorted(flags)) if flags else "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
