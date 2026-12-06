#!/usr/bin/env python3
"""Crawl prompt-image author public link graph.

The prompt GIF resolves to Bahamut/Plurk user stu990450 (display shin5575).
This script follows that user's public profile links (Blogspot/Clibo/Bahamut
tabs) and Blogger feeds, then scans for challenge-relevant clue strings.
"""

from __future__ import annotations

import html
import json
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
PAGES = OUT / "osint_author_pages"
PAGES.mkdir(exist_ok=True)

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)

SEEDS = [
    "https://circlecan.blogspot.com/",
    "https://circlecan.blogspot.com/feeds/posts/default?alt=rss&max-results=100",
    "https://circlecan.blogspot.com/sitemap.xml",
    "https://clibo.tw/users/shin5575",
    "https://home.gamer.com.tw/profile/index_creation.php?owner=stu990450",
    "https://home.gamer.com.tw/profile/index_forum.php?owner=stu990450",
    "https://home.gamer.com.tw/profile/index_feed.php?owner=stu990450",
    "https://home.gamer.com.tw/profile/index_acg_showcase.php?owner=stu990450",
    "https://forum.gamer.com.tw/C.php?bsn=47099&snA=1632",
    "https://forum.gamer.com.tw/Co.php?bsn=47099&sn=4770",
]

ALLOW_HOSTS = {
    "circlecan.blogspot.com",
    "clibo.tw",
    "home.gamer.com.tw",
    "forum.gamer.com.tw",
}

FLAG_RE = re.compile(r"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}", re.I)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
LINK_RE = re.compile(r'href=["\']([^"\']+)["\']', re.I)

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
    "stu990450",
    "shin5575",
    "睦",
    "小黃瓜",
    "黃瓜",
    "阿北睦雞卡",
    "不會有事",
]


def safe_name(url: str) -> str:
    parsed = urlparse(url)
    base = parsed.netloc + parsed.path
    if parsed.query:
        base += "_" + parsed.query
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", base).strip("_")[:180] or "index"


def fetch(url: str) -> tuple[int | None, str, bytes, str, str]:
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xml,*/*"})
    try:
        with urlopen(req, timeout=12) as resp:
            body = resp.read(1_000_000)
            ctype = resp.headers.get("Content-Type", "")
            return resp.status, resp.geturl(), body, ctype, ""
    except HTTPError as exc:
        body = exc.read(300_000)
        return exc.code, exc.geturl(), body, exc.headers.get("Content-Type", ""), ""
    except (URLError, TimeoutError, OSError) as exc:
        return None, url, b"", "", repr(exc)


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
    start = 0
    while len(out) < 6:
        idx = low.find(n, start)
        if idx < 0:
            break
        out.append(text[max(0, idx - 180) : min(len(text), idx + len(needle) + 180)])
        start = idx + len(needle)
    return out


def html_links(raw: str, base: str) -> list[str]:
    links = []
    for m in LINK_RE.finditer(raw):
        link = html.unescape(m.group(1)).strip()
        if not link or link.startswith(("#", "javascript:", "mailto:")):
            continue
        abs_url = urljoin(base, link)
        host = urlparse(abs_url).netloc.lower()
        if host in ALLOW_HOSTS:
            links.append(abs_url)
    return links


def xml_links(raw: bytes) -> list[str]:
    links = []
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return links
    for elem in root.iter():
        tag = elem.tag.rsplit("}", 1)[-1].lower()
        if tag in {"loc", "link"} and elem.text:
            url = elem.text.strip()
            if urlparse(url).netloc.lower() in ALLOW_HOSTS:
                links.append(url)
    return links


def main() -> None:
    queue = list(SEEDS)
    seen: set[str] = set()
    rows = []
    for url in queue:
        if url in seen or len(seen) >= 80:
            continue
        seen.add(url)
        status, final_url, body, ctype, err = fetch(url)
        raw = body.decode("utf-8", "replace")
        text = strip_html(raw)
        flags = FLAG_RE.findall(text)
        clue_hits = [c for c in CLUES if c.lower() in text.lower()]
        page_name = safe_name(final_url or url)
        suffix = ".xml" if "xml" in ctype or final_url.endswith(".xml") else ".html"
        saved = PAGES / f"{page_name}{suffix}"
        saved.write_bytes(body)
        links = html_links(raw, final_url) + xml_links(body)
        for link in links:
            if link not in seen and link not in queue and len(queue) < 120:
                if any(p in link for p in ("/search", "/label/", "feeds/posts", "sitemap", "archive", "2024", "2025", "47099", "stu990450", "shin5575")):
                    queue.append(link)
        row = {
            "url": url,
            "final_url": final_url,
            "status": status,
            "content_type": ctype,
            "title": title(raw),
            "saved": str(saved.relative_to(OUT)),
            "flags": flags,
            "clue_hits": clue_hits,
            "contexts": {c: contexts(text, c) for c in clue_hits[:10]},
            "links_kept": links[:40],
            "error": err,
        }
        rows.append(row)
        print(
            f"{len(seen):02d} status={status} clues={','.join(clue_hits)[:40]} "
            f"title={row['title'][:70]} url={final_url}"
        )
        time.sleep(0.25)

    (OUT / "osint_author_link_crawl.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    md = ["# Prompt author link crawl", "", f"Fetched {len(rows)} public pages from the stu990450/shin5575 link graph.", ""]
    for r in rows:
        if r["flags"] or r["clue_hits"]:
            md.append(f"- `{r['saved']}` status={r['status']} title={r['title']!r} clues={r['clue_hits']} flags={r['flags']}")
            for clue, ctxs in r["contexts"].items():
                for ctx in ctxs[:3]:
                    md.append(f"  - {clue}: {ctx[:300]}")
            for link in r["links_kept"][:10]:
                md.append(f"  - link: {link}")
    (OUT / "osint_author_link_crawl.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Wrote {OUT / 'osint_author_link_crawl.json'}")
    print(f"Wrote {OUT / 'osint_author_link_crawl.md'}")


if __name__ == "__main__":
    main()
