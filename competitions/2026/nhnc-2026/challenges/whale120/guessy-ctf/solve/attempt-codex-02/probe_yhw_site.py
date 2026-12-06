#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html.parser
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


OUT = Path(__file__).resolve().parent / "yhw_probe"
RAW = OUT / "raw"
TEXT = OUT / "text"

KEYWORDS = [
    "NHNC",
    "Guessy",
    "guessy",
    "guess",
    "denny",
    "Denny",
    "200897",
    "birthday",
    "birth",
    "flag",
    "password",
    "passcode",
    "secret",
    "discord",
    "whale",
    "William",
    "YHW",
]


class LinkParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = dict(attrs)
        for key in ("href", "src", "data-src"):
            value = attrs_d.get(key)
            if value:
                self.links.append(value)


def safe_name(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    path = parsed.netloc + parsed.path
    if parsed.query:
        path += "_" + parsed.query
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", path.strip("/"))
    return name[:180] or "root"


def fetch(url: str, timeout: float = 15.0) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "codex-ctf-osint/1.0 (+read-only public fetch)",
            "Accept": "text/html,application/xhtml+xml,application/xml,text/plain,*/*;q=0.8",
        },
    )
    meta = {"url": url, "ok": False, "status": None, "headers": {}, "error": None}
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context()) as resp:
            data = resp.read(2_000_000)
            meta.update(
                ok=True,
                status=getattr(resp, "status", None),
                final_url=resp.geturl(),
                headers={k.lower(): v for k, v in resp.headers.items()},
                sha256=hashlib.sha256(data).hexdigest(),
                size=len(data),
            )
    except urllib.error.HTTPError as e:
        data = e.read(200_000)
        meta.update(
            status=e.code,
            error=f"HTTPError: {e}",
            final_url=getattr(e, "url", url),
            headers={k.lower(): v for k, v in e.headers.items()},
            sha256=hashlib.sha256(data).hexdigest(),
            size=len(data),
        )
    except Exception as e:
        data = b""
        meta["error"] = repr(e)

    stem = safe_name(url)
    (RAW / f"{stem}.bin").write_bytes(data)
    (RAW / f"{stem}.meta.json").write_text(json.dumps(meta, indent=2, sort_keys=True), encoding="utf-8")
    text = data.decode("utf-8", errors="replace")
    (TEXT / f"{stem}.txt").write_text(text, encoding="utf-8")
    return {"url": url, "meta": meta, "text_file": str((TEXT / f"{stem}.txt").relative_to(OUT.parent)), "text": text}


def extract_links(base_url: str, text: str) -> list[str]:
    parser = LinkParser()
    try:
        parser.feed(text)
    except Exception:
        pass
    out: list[str] = []
    for link in parser.links:
        abs_url = urllib.parse.urljoin(base_url, link)
        parsed = urllib.parse.urlparse(abs_url)
        if parsed.scheme in ("http", "https") and parsed.netloc in {"yhw.tw", "www.yhw.tw"}:
            out.append(abs_url)
    return sorted(set(out))


def keyword_hits(records: list[dict]) -> list[dict]:
    hits: list[dict] = []
    for rec in records:
        text = rec["text"]
        for kw in KEYWORDS:
            for m in re.finditer(re.escape(kw), text, flags=0):
                start = max(0, m.start() - 160)
                end = min(len(text), m.end() + 160)
                hits.append(
                    {
                        "url": rec["url"],
                        "keyword": kw,
                        "offset": m.start(),
                        "snippet": text[start:end].replace("\n", "\\n"),
                    }
                )
    return hits


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    TEXT.mkdir(parents=True, exist_ok=True)

    seeds = [
        "https://yhw.tw/site",
        "https://yhw.tw/site/",
        "https://yhw.tw/",
        "https://yhw.tw/robots.txt",
        "https://yhw.tw/sitemap.xml",
    ]
    records: list[dict] = []
    seen: set[str] = set()

    for url in seeds:
        if url in seen:
            continue
        seen.add(url)
        rec = fetch(url)
        records.append(rec)
        time.sleep(0.2)

    linked: list[str] = []
    for rec in records[:3]:
        linked.extend(extract_links(rec["url"], rec["text"]))
    linked = sorted(set(linked))

    # Limit linked fetches to same-host static assets/pages that the landing pages explicitly reference.
    for url in linked[:80]:
        if url in seen:
            continue
        seen.add(url)
        rec = fetch(url)
        records.append(rec)
        time.sleep(0.2)

    hits = keyword_hits(records)
    summary = {
        "fetched": len(records),
        "linked_seen": linked,
        "hits": hits,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(f"[{hit['keyword']}] {hit['url']} @ {hit['offset']}: {hit['snippet']}\n")

    print(f"fetched={len(records)} linked={len(linked)} hits={len(hits)}")
    for hit in hits[:40]:
        print(f"- {hit['keyword']} {hit['url']} :: {hit['snippet'][:240]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
