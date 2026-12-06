#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html.parser
import json
import re
import ssl
import time
import urllib.parse
import urllib.request
import urllib.error
from pathlib import Path


OUT = Path(__file__).resolve().parent / "yhw_targets_probe"
RAW = OUT / "raw"
TEXT = OUT / "text"

HOST_ALLOW = {
    "garden.yhw.tw",
    "coolhome.yhw.tw",
    "yuanhau-v4dot1-git-beta-yhwtw.vercel.app",
    "siteurl.pleaseuse.me",
}

KEYWORDS = [
    "NHNC",
    "Guessy",
    "guess",
    "denny",
    "Denny",
    "200897",
    "birthday",
    "birth",
    "flag",
    "FLAG",
    "secret",
    "password",
    "passcode",
    "Discord",
    "discord",
    "William",
    "whale",
    "siteurl",
    "pleaseuse",
    "betasoftware",
    "yhw",
    "yuan",
]


class LinkParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = dict(attrs)
        for key in ("href", "src"):
            val = attrs_d.get(key)
            if val:
                self.links.append(val)


def safe_name(url: str) -> str:
    p = urllib.parse.urlparse(url)
    name = p.netloc + p.path
    if p.query:
        name += "_" + p.query
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name.strip("/"))[:180] or "root"


def fetch(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "codex-ctf-osint/1.0 (+read-only public fetch)",
            "Accept": "text/html,application/xhtml+xml,application/xml,text/plain,*/*;q=0.8",
        },
    )
    meta = {"url": url, "ok": False, "status": None, "headers": {}, "error": None}
    data = b""
    try:
        with urllib.request.urlopen(req, timeout=15, context=ssl.create_default_context()) as resp:
            data = resp.read(2_000_000)
            meta.update(
                ok=True,
                status=getattr(resp, "status", None),
                final_url=resp.geturl(),
                headers={k.lower(): v for k, v in resp.headers.items()},
            )
    except urllib.error.HTTPError as e:
        data = e.read(500_000)
        meta.update(
            status=e.code,
            final_url=getattr(e, "url", url),
            error=f"HTTPError: {e}",
            headers={k.lower(): v for k, v in e.headers.items()},
        )
    except Exception as e:
        meta["error"] = repr(e)
    meta["size"] = len(data)
    meta["sha256"] = hashlib.sha256(data).hexdigest()
    stem = safe_name(url)
    (RAW / f"{stem}.bin").write_bytes(data)
    (RAW / f"{stem}.meta.json").write_text(json.dumps(meta, indent=2, sort_keys=True), encoding="utf-8")
    text = data.decode("utf-8", errors="replace")
    (TEXT / f"{stem}.txt").write_text(text, encoding="utf-8")
    return {"url": url, "meta": meta, "text": text}


def extract_links(base: str, text: str) -> list[str]:
    parser = LinkParser()
    try:
        parser.feed(text)
    except Exception:
        pass
    out = set()
    for link in parser.links:
        url = urllib.parse.urljoin(base, link)
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme in ("http", "https") and parsed.netloc in HOST_ALLOW:
            out.add(url)
    return sorted(out)


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    TEXT.mkdir(parents=True, exist_ok=True)
    seeds = [
        "https://garden.yhw.tw/2026/start-the-year",
        "https://garden.yhw.tw/robots.txt",
        "https://garden.yhw.tw/sitemap.xml",
        "https://coolhome.yhw.tw/",
        "https://coolhome.yhw.tw/new.html",
        "https://coolhome.yhw.tw/robots.txt",
        "https://coolhome.yhw.tw/sitemap.xml",
        "https://yuanhau-v4dot1-git-beta-yhwtw.vercel.app/?_vercel_share=w8NByFvWEwvnkMhdVypF6frfHxXTIuU1",
        "https://yuanhau-v4dot1-git-beta-yhwtw.vercel.app/robots.txt",
        "https://yuanhau-v4dot1-git-beta-yhwtw.vercel.app/sitemap.xml",
    ]
    seen: set[str] = set()
    records: list[dict] = []
    queue = list(seeds)
    while queue and len(records) < 120:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        rec = fetch(url)
        records.append(rec)
        for link in extract_links(rec["url"], rec["text"]):
            if link not in seen and len(queue) < 160:
                queue.append(link)
        time.sleep(0.2)

    hits: list[dict] = []
    for rec in records:
        for kw in KEYWORDS:
            for m in re.finditer(re.escape(kw), rec["text"]):
                hits.append(
                    {
                        "url": rec["url"],
                        "keyword": kw,
                        "offset": m.start(),
                        "snippet": rec["text"][max(0, m.start() - 160): m.end() + 160].replace("\n", "\\n"),
                    }
                )

    summary = {
        "records": [
            {
                "url": rec["url"],
                "status": rec["meta"].get("status"),
                "final_url": rec["meta"].get("final_url"),
                "content_type": rec["meta"].get("headers", {}).get("content-type"),
                "size": rec["meta"].get("size"),
                "error": rec["meta"].get("error"),
            }
            for rec in records
        ],
        "hits": hits,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(f"[{hit['keyword']}] {hit['url']} @ {hit['offset']}: {hit['snippet']}\n")

    print(f"records={len(records)} hits={len(hits)}")
    for rec in summary["records"][:40]:
        print(f"{rec['status']} {rec['url']} -> {rec['final_url']} size={rec['size']} type={rec['content_type']}")
    for hit in hits[:60]:
        print(f"hit {hit['keyword']} {hit['url']} :: {hit['snippet'][:260]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
