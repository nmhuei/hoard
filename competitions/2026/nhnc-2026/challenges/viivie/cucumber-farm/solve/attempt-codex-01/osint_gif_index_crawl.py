#!/usr/bin/env python3
"""Fetch public GIF index/search pages linked to the prompt-image author."""

from __future__ import annotations

import html
import json
import re
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
PAGES = OUT / "osint_gif_index_pages"
PAGES.mkdir(exist_ok=True)

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)

URLS = [
    "https://circlecan.blogspot.com/p/gif-page-1.html",
    "https://circlecan.blogspot.com/p/gif-page-2.html",
    "https://circlecan.blogspot.com/p/gif-page-3.html",
    "https://giphy.com/circlecan",
    "https://giphy.com/circlecan/bangdream",
    "https://giphy.com/search/circlecan-mutsumi",
    "https://giphy.com/search/circlecan8",
]

SEARCH_QUERIES = [
    '"Shin5575" "NHNC"',
    '"Shin5575" "cucumber"',
    '"circlecan" "mutsumi"',
    '"circlecan8"',
    '"circlecan" "NHNC"',
    '"circlecan" "小黃瓜"',
    '"circlecan" "黃瓜"',
    '"circlacan33" "flag"',
]

FLAG_RE = re.compile(r"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}", re.I)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
TAG_RE = re.compile(r"(?:#|%23)([A-Za-z0-9_\-\u4e00-\u9fff]{2,40})")
ALT_RE = re.compile(r'alt=["\']([^"\']{1,160})["\']', re.I)
WORD_RE = re.compile(r"[A-Za-z0-9_\-\u4e00-\u9fff]{3,80}")

CLUES = [
    "NHNC",
    "grey{",
    "flag",
    "cucumber",
    "mutsumi",
    "wakaba",
    "secret",
    "redeem",
    "teagod",
    "viivie",
    "itsneversun",
    "circlecan8",
    "circlecan",
    "shin5575",
    "小黃瓜",
    "黃瓜",
    "睦",
    "若葉",
    "阿北睦雞卡",
]


def safe_name(url: str) -> str:
    parsed = urlparse(url)
    base = parsed.netloc + parsed.path
    if parsed.query:
        base += "_" + parsed.query
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", base).strip("_")[:180] or "index"


def fetch(url: str) -> tuple[int | None, str, bytes, str]:
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,*/*"})
    try:
        with urlopen(req, timeout=14) as resp:
            return resp.status, resp.geturl(), resp.read(1_000_000), ""
    except HTTPError as exc:
        return exc.code, exc.geturl(), exc.read(300_000), ""
    except (URLError, TimeoutError, OSError) as exc:
        return None, url, b"", repr(exc)


def strip_html(raw: str) -> str:
    raw = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    return re.sub(r"\s+", " ", raw).strip()


def title(raw: str) -> str:
    m = TITLE_RE.search(raw)
    if not m:
        return ""
    return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()


def contexts(text: str, needle: str) -> list[str]:
    low = text.lower()
    n = needle.lower()
    out = []
    pos = 0
    while len(out) < 8:
        idx = low.find(n, pos)
        if idx < 0:
            break
        out.append(text[max(0, idx - 180) : min(len(text), idx + len(needle) + 180)])
        pos = idx + len(needle)
    return out


def duckduckgo_url(query: str) -> str:
    return "https://duckduckgo.com/html/?q=" + quote(query)


def main() -> None:
    targets = URLS + [duckduckgo_url(q) for q in SEARCH_QUERIES]
    rows = []
    tokens: set[str] = set()
    for url in targets:
        status, final_url, body, err = fetch(url)
        raw = body.decode("utf-8", "replace")
        text = strip_html(raw)
        flags = FLAG_RE.findall(text)
        clue_hits = [c for c in CLUES if c.lower() in text.lower()]
        tags = sorted(set(TAG_RE.findall(raw)))
        alts = sorted(set(html.unescape(a) for a in ALT_RE.findall(raw)))
        for word in WORD_RE.findall(text[:200_000]):
            lw = word.lower()
            if any(k in lw for k in ("mutsumi", "wakaba", "circlecan", "cucumber", "secret", "flag", "nhnc", "grey", "黃瓜", "睦")):
                tokens.add(word)
        saved = PAGES / (safe_name(final_url or url) + ".html")
        saved.write_bytes(body)
        row = {
            "url": url,
            "final_url": final_url,
            "status": status,
            "title": title(raw),
            "saved": str(saved.relative_to(OUT)),
            "flags": flags,
            "clue_hits": clue_hits,
            "tags": tags[:100],
            "alts": [a for a in alts if any(c.lower() in a.lower() for c in CLUES)][:100],
            "contexts": {c: contexts(text, c) for c in clue_hits[:10]},
            "error": err,
        }
        rows.append(row)
        print(f"status={status} title={row['title'][:70]} clues={','.join(clue_hits)[:50]} url={final_url}")
        time.sleep(0.4)

    (OUT / "osint_gif_index_crawl.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    md = ["# Public GIF index/search crawl", ""]
    for r in rows:
        if r["flags"] or r["clue_hits"] or r["tags"] or r["alts"]:
            md.append(f"- `{r['saved']}` status={r['status']} title={r['title']!r} clues={r['clue_hits']} flags={r['flags']}")
            if r["tags"]:
                md.append("  - tags: " + ", ".join(r["tags"][:40]))
            if r["alts"]:
                for alt in r["alts"][:20]:
                    md.append(f"  - alt: {alt}")
            for clue, ctxs in r["contexts"].items():
                for ctx in ctxs[:3]:
                    md.append(f"  - {clue}: {ctx[:300]}")
    (OUT / "osint_gif_index_crawl.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (OUT / "osint_gif_tokens.txt").write_text("\n".join(sorted(tokens)) + "\n", encoding="utf-8")
    print(f"Wrote {OUT / 'osint_gif_index_crawl.json'}")
    print(f"Wrote {OUT / 'osint_gif_index_crawl.md'}")
    print(f"Wrote {OUT / 'osint_gif_tokens.txt'} ({len(tokens)} tokens)")


if __name__ == "__main__":
    main()
