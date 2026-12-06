#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html.parser
import json
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


OUT = Path(__file__).resolve().parent / "yhw_allowed_probe"
RAW = OUT / "raw"
TEXT = OUT / "text"

KEYWORDS = [
    "NHNC",
    "Guessy",
    "guess",
    "denny",
    "200897",
    "birthday",
    "flag",
    "secret",
    "site",
    "betasoftware",
    "yuanhaucombeta",
    "webmaster",
    "pleaseuse",
    "redirect",
    "ERR_",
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


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


NO_REDIRECT_OPENER = urllib.request.build_opener(NoRedirect)


def safe_name(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    name = parsed.netloc + parsed.path
    if parsed.query:
        name += "_" + parsed.query
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name.strip("/"))[:180] or "root"


def fetch(url: str, follow: bool) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "codex-ctf-osint/1.0 (+read-only public fetch)",
            "Accept": "text/html,application/xhtml+xml,application/xml,text/plain,*/*;q=0.8",
        },
    )
    opener = urllib.request if follow else NO_REDIRECT_OPENER
    meta = {"url": url, "follow_redirects": follow, "ok": False, "status": None, "headers": {}, "error": None}
    data = b""
    try:
        with opener.urlopen(req, timeout=15, context=ssl.create_default_context()) as resp:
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
    suffix = "follow" if follow else "noredir"
    stem = safe_name(url) + f"__{suffix}"
    (RAW / f"{stem}.bin").write_bytes(data)
    (RAW / f"{stem}.meta.json").write_text(json.dumps(meta, indent=2, sort_keys=True), encoding="utf-8")
    text = data.decode("utf-8", errors="replace")
    (TEXT / f"{stem}.txt").write_text(text, encoding="utf-8")
    return {"url": url, "follow": follow, "meta": meta, "text": text}


def links(base: str, text: str) -> list[str]:
    parser = LinkParser()
    try:
        parser.feed(text)
    except Exception:
        pass
    out = []
    for link in parser.links:
        url = urllib.parse.urljoin(base, link)
        if urllib.parse.urlparse(url).scheme in ("http", "https"):
            out.append(url)
    return sorted(set(out))


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    TEXT.mkdir(parents=True, exist_ok=True)
    seeds = [
        "https://yhw.tw/2026",
        "https://yhw.tw/2026/",
        "https://yhw.tw/a",
        "https://yhw.tw/a/",
        "https://yhw.tw/home",
        "https://yhw.tw/home/",
        "https://yhw.tw/yuanhaucombeta",
        "https://yhw.tw/yuanhaucombeta/",
        "https://siteurl.pleaseuse.me/",
        "https://siteurl.pleaseuse.me/site",
        "https://siteurl.pleaseuse.me/site/",
        "https://siteurl.pleaseuse.me/site/err?type=ERR_REDIRECT_NOT_FOUND&id=betasoftware",
        "https://siteurl.pleaseuse.me/err?type=ERR_REDIRECT_NOT_FOUND&id=betasoftware",
    ]
    records: list[dict] = []
    seen: set[tuple[str, bool]] = set()

    for url in seeds:
        for follow in (False, True):
            key = (url, follow)
            if key in seen:
                continue
            seen.add(key)
            records.append(fetch(url, follow))
            time.sleep(0.2)

    explicit_links: list[str] = []
    for rec in records:
        explicit_links.extend(links(rec["url"], rec["text"]))
    explicit_links = sorted(set(explicit_links))
    for url in explicit_links[:50]:
        host = urllib.parse.urlparse(url).netloc
        if host not in {"siteurl.pleaseuse.me", "yhw.tw", "www.yhw.tw"}:
            continue
        key = (url, True)
        if key in seen:
            continue
        seen.add(key)
        records.append(fetch(url, True))
        time.sleep(0.2)

    hits: list[dict] = []
    for rec in records:
        for kw in KEYWORDS:
            for m in re.finditer(re.escape(kw), rec["text"]):
                hits.append(
                    {
                        "url": rec["url"],
                        "follow": rec["follow"],
                        "keyword": kw,
                        "offset": m.start(),
                        "snippet": rec["text"][max(0, m.start() - 140): m.end() + 140].replace("\n", "\\n"),
                    }
                )

    redirects = []
    for rec in records:
        h = rec["meta"].get("headers", {})
        if "location" in h or rec["meta"].get("final_url") != rec["url"]:
            redirects.append(
                {
                    "url": rec["url"],
                    "follow": rec["follow"],
                    "status": rec["meta"].get("status"),
                    "location": h.get("location"),
                    "final_url": rec["meta"].get("final_url"),
                    "size": rec["meta"].get("size"),
                }
            )

    summary = {
        "records": [
            {
                "url": rec["url"],
                "follow": rec["follow"],
                "status": rec["meta"].get("status"),
                "final_url": rec["meta"].get("final_url"),
                "location": rec["meta"].get("headers", {}).get("location"),
                "size": rec["meta"].get("size"),
                "content_type": rec["meta"].get("headers", {}).get("content-type"),
                "error": rec["meta"].get("error"),
            }
            for rec in records
        ],
        "redirects": redirects,
        "explicit_links": explicit_links,
        "hits": hits,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(f"[{hit['keyword']}] follow={hit['follow']} {hit['url']} @ {hit['offset']}: {hit['snippet']}\n")

    print(f"records={len(records)} explicit_links={len(explicit_links)} hits={len(hits)} redirects={len(redirects)}")
    for item in redirects[:30]:
        print(f"redirect {item['status']} follow={item['follow']} {item['url']} -> {item.get('location') or item.get('final_url')}")
    for hit in hits[:40]:
        print(f"hit {hit['keyword']} follow={hit['follow']} {hit['url']} :: {hit['snippet'][:220]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
