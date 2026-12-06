#!/usr/bin/env python3
import html
import json
import re
import time
from pathlib import Path
from urllib.parse import quote_plus, unquote, urlparse, parse_qs
from urllib.request import Request, urlopen


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "public-writeup-search-probe" / time.strftime("%Y%m%d-%H%M%S")
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

QUERIES = [
    '"cucumber farm" "No Hack No CTF"',
    '"cucumber farm" "NHNC 2026"',
    '"cucumber farm" "viivie"',
    '"flag-cucumber" "cucumber farm"',
    '"chal3.teagod.tech" "NHNC"',
    '"神秘功能的金色小黃瓜"',
    '"I love Mutsumi" "cucumber farm"',
    '"NHNC{". "cucumber"',
]

ENGINES = {
    "bing": "https://www.bing.com/search?q={q}",
    "brave": "https://search.brave.com/search?q={q}&source=web",
    "mojeek": "https://www.mojeek.com/search?q={q}",
}

LINK_RE = re.compile(r"<a[^>]+href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", re.I | re.S)


def clean_link(engine, href):
    href = html.unescape(href)
    if engine == "bing" and href.startswith("/"):
        return None
    if engine == "bing" and "bing.com/ck/a" in href:
        parsed = urlparse(href)
        qs = parse_qs(parsed.query)
        if "u" in qs:
            return unquote(qs["u"][0])
    if href.startswith("http"):
        return href
    return None


def fetch(url):
    req = Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    })
    with urlopen(req, timeout=20) as resp:
        data = resp.read(400_000)
        return resp.status, dict(resp.headers.items()), data.decode("utf-8", "replace")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    records = []
    flags = []
    for query in QUERIES:
        for engine, template in ENGINES.items():
            url = template.format(q=quote_plus(query))
            record = {"query": query, "engine": engine, "url": url}
            try:
                status, headers, text = fetch(url)
                raw_file = f"{engine}_{len(records):02d}.html"
                (OUT / raw_file).write_text(text, encoding="utf-8", errors="replace")
                links = []
                for href, title_html in LINK_RE.findall(text):
                    link = clean_link(engine, href)
                    if not link:
                        continue
                    title = re.sub(r"<[^>]+>", " ", title_html)
                    title = re.sub(r"\s+", " ", html.unescape(title)).strip()
                    if link not in {row["url"] for row in links}:
                        links.append({"url": link, "title": title[:200]})
                    if len(links) >= 12:
                        break
                found = FLAG_RE.findall(text)
                flags.extend(found)
                record.update({
                    "status": status,
                    "content_type": headers.get("Content-Type"),
                    "raw_file": raw_file,
                    "flags": found,
                    "links": links,
                    "preview": text[:1000],
                })
            except Exception as exc:
                record["error"] = repr(exc)
            records.append(record)

    summary = {
        "queries": QUERIES,
        "records": records,
        "flags": sorted(set(flags)),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "flag_count": len(summary["flags"]),
        "records": len(records),
        "records_with_links": sum(1 for r in records if r.get("links")),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
