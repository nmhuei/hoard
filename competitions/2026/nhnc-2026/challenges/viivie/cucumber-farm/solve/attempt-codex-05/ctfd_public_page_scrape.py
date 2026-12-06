#!/usr/bin/env python3
import datetime as dt
import json
import re
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
BASE = "https://nhnc.ic3dt3a.org"
UA = "codex-cucumber-farm-public-ctfd-scrape/1.0"
MAX_ASSETS = 20
MAX_BODY = 1_500_000


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "script" and attr.get("src"):
            self.links.append(attr["src"])
        if tag == "link" and attr.get("href"):
            href = attr["href"]
            if href.endswith((".js", ".css")):
                self.links.append(href)


def stamp() -> str:
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def fetch(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read(MAX_BODY + 1)
            truncated = len(body) > MAX_BODY
            if truncated:
                body = body[:MAX_BODY]
            return {
                "url": url,
                "status": resp.status,
                "content_type": resp.headers.get("Content-Type", ""),
                "truncated": truncated,
                "body": body.decode("utf-8", "replace"),
                "error": "",
            }
    except Exception as e:
        return {
            "url": url,
            "status": 0,
            "content_type": "",
            "truncated": False,
            "body": "",
            "error": f"{type(e).__name__}:{e}",
        }


def extract_chal3(text: str) -> list[str]:
    urls = set(re.findall(r"https?://[A-Za-z0-9_.:-]*chal3\.teagod\.tech(?::8001)?/?", text))
    hosts = re.findall(r"\b[0-9a-f]{16,64}\.chal3\.teagod\.tech(?::8001)?\b", text)
    for host in hosts:
        if ":" not in host:
            host += ":8001"
        urls.add("http://" + host.rstrip("/") + "/")
    return sorted(url.rstrip("/") + "/" for url in urls)


def line_hits(text: str) -> list[dict]:
    hits = []
    for idx, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        if any(term in low for term in ("cucumber", "viivie", "chal3.teagod", "flag-cucumber", "challenge_id")):
            compact = re.sub(r"\s+", " ", line.strip())
            compact = re.sub(r"([A-Za-z0-9_-]{28,})", lambda m: f"<redacted:{len(m.group(1))} chars>", compact)
            hits.append({"line": idx, "text": compact[:500]})
        if len(hits) >= 20:
            break
    return hits


def absolute(url: str) -> str:
    return urllib.parse.urljoin(BASE + "/", url)


def main() -> int:
    outdir = ATTEMPT_DIR / "ctfd-public-page-scrape" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    start_paths = ["/", "/challenges", "/scoreboard"]
    records = []
    assets = []
    seen_assets = set()
    for path in start_paths:
        rec = fetch(absolute(path))
        body = rec.pop("body")
        parser = AssetParser()
        parser.feed(body)
        records.append({
            **rec,
            "path": path,
            "mentions": line_hits(body),
            "chal3_urls": extract_chal3(body),
            "body_preview": body[:1200].replace("\n", "\\n"),
        })
        for link in parser.links:
            full = absolute(link)
            if urllib.parse.urlparse(full).netloc == urllib.parse.urlparse(BASE).netloc:
                seen_assets.add(full)
    for url in sorted(seen_assets)[:MAX_ASSETS]:
        rec = fetch(url)
        body = rec.pop("body")
        assets.append({
            **rec,
            "mentions": line_hits(body),
            "chal3_urls": extract_chal3(body),
            "body_preview": body[:600].replace("\n", "\\n"),
        })
    all_urls = sorted(set(url for r in records + assets for url in r.get("chal3_urls", [])))
    summary = {
        "approach": "public CTFd rendered-page and same-origin static-asset scrape",
        "base": BASE,
        "pages": records,
        "assets_checked": assets,
        "chal3_urls": all_urls,
    }
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    interesting = all_urls or any(r["mentions"] for r in records + assets)
    return 0 if interesting else 2


if __name__ == "__main__":
    raise SystemExit(main())
