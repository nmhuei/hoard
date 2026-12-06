#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html
import json
import re
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path


OUT = Path(__file__).resolve().parent / "denny_social_probe"
RAW = OUT / "raw"
TEXT = OUT / "text"

URLS = [
    "https://m.facebook.com/denny.lin.33344/",
    "https://m.facebook.com/denny.lin.33344/about/",
    "https://www.facebook.com/denny.lin.33344?locale=zh_TW",
    "https://www.facebook.com/denny.lin.33344/posts/1586171402166902/",
    "https://www.facebook.com/denny.lin.33344/posts/1586045988846110/",
    "https://www.instagram.com/denny_web/",
    "https://www.threads.net/@denny_web",
    "https://linktr.ee/denny_web",
]

KEYWORDS = [
    "NHNC",
    "Guessy",
    "guess",
    "denny",
    "Denny",
    "Lin",
    "birthday",
    "Birth",
    "born",
    "2008",
    "200897",
    "0907",
    "09/07",
    "9月",
    "生日",
    "17",
    "CTF",
    "flag",
    "blog",
    "denny.li",
    "yhw.tw",
]


def safe_name(url: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", url.replace("https://", "").strip("/"))[:180] or "root"


def strip_html(text: str) -> str:
    text = re.sub(r"<script\b[^>]*>.*?</script>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<style\b[^>]*>.*?</style>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def fetch(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_6) AppleWebKit/537.36 Chrome/126 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml,text/plain,*/*;q=0.8",
            "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
        },
    )
    data = b""
    meta = {"url": url, "status": None, "final_url": None, "headers": {}, "error": None}
    try:
        with urllib.request.urlopen(req, timeout=20, context=ssl.create_default_context()) as resp:
            data = resp.read(3_000_000)
            meta.update(
                status=getattr(resp, "status", None),
                final_url=resp.geturl(),
                headers={k.lower(): v for k, v in resp.headers.items()},
            )
    except urllib.error.HTTPError as e:
        data = e.read(1_000_000)
        meta.update(
            status=e.code,
            final_url=getattr(e, "url", url),
            headers={k.lower(): v for k, v in e.headers.items()},
            error=f"HTTPError: {e}",
        )
    except Exception as e:
        meta["error"] = repr(e)
    meta["size"] = len(data)
    meta["sha256"] = hashlib.sha256(data).hexdigest()
    stem = safe_name(url)
    (RAW / f"{stem}.bin").write_bytes(data)
    (RAW / f"{stem}.meta.json").write_text(json.dumps(meta, indent=2, sort_keys=True), encoding="utf-8")
    full_text = data.decode("utf-8", errors="replace")
    clean = strip_html(full_text)
    (TEXT / f"{stem}.html.txt").write_text(full_text, encoding="utf-8")
    (TEXT / f"{stem}.clean.txt").write_text(clean, encoding="utf-8")
    return {"url": url, "meta": meta, "text": full_text, "clean": clean}


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    TEXT.mkdir(parents=True, exist_ok=True)
    records = []
    for url in URLS:
        records.append(fetch(url))
        time.sleep(0.5)

    hits = []
    for rec in records:
        combined = rec["text"] + "\n" + rec["clean"]
        for kw in KEYWORDS:
            for m in re.finditer(re.escape(kw), combined, flags=0):
                hits.append(
                    {
                        "url": rec["url"],
                        "keyword": kw,
                        "offset": m.start(),
                        "snippet": combined[max(0, m.start() - 180): m.end() + 180].replace("\n", "\\n"),
                    }
                )

    # Extract candidate date-like values and profile IDs for later ranking.
    date_like = []
    for rec in records:
        for pat in [
            r"\b20(?:0[6-9]|1[0-2])[-/.年 ]?(?:0?[1-9]|1[0-2])[-/.月 ]?(?:0?[1-9]|[12]\d|3[01])\b",
            r"\b(?:0?[1-9]|1[0-2])[-/.月 ](?:0?[1-9]|[12]\d|3[01])\b",
            r"\b\d{6,8}\b",
        ]:
            for m in re.finditer(pat, rec["clean"]):
                val = m.group(0)
                if val not in {d["value"] for d in date_like}:
                    date_like.append({"value": val, "url": rec["url"], "context": rec["clean"][max(0, m.start() - 120):m.end() + 120]})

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
        "date_like": date_like[:100],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    with (OUT / "hits.txt").open("w", encoding="utf-8") as f:
        for hit in hits:
            f.write(f"[{hit['keyword']}] {hit['url']} @ {hit['offset']}: {hit['snippet']}\n")
    print(f"records={len(records)} hits={len(hits)} date_like={len(date_like)}")
    for rec in summary["records"]:
        print(f"{rec['status']} {rec['url']} -> {rec['final_url']} size={rec['size']} err={rec['error']}")
    for d in date_like[:30]:
        print(f"date {d['value']} from {d['url']} :: {d['context'][:220]}")
    for hit in hits[:60]:
        print(f"hit {hit['keyword']} {hit['url']} :: {hit['snippet'][:240]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
