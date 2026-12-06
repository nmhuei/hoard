#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ctfd-html-asset-probe"
BODY_DIR = OUT / "bodies"
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
NEEDLES = ["cucumber", "chal3.teagod.tech", "flag-cucumber", "viivie", "Mutsumi", "若葉睦", "connection_info", "solution", "hint"]


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def safe_name(url):
    return re.sub(r"[^A-Za-z0-9_.=-]+", "_", url.strip("/"))[:180] or "root"


def token():
    for p in [Path("/work/.token"), Path(".token")]:
        try:
            v = p.read_text().strip()
        except Exception:
            continue
        if 20 <= len(v) <= 300:
            return str(p), v
    return None, None


def redact(s):
    if s is None:
        return s
    s = re.sub(r"NHNC\{[^}\r\n]{1,200}\}", "<redacted-flag-like>", str(s))
    return re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))}>", s)


def fetch(url, tok=None):
    headers = {"User-Agent": UA, "Accept": "text/html,application/javascript,application/json,*/*"}
    if tok:
        headers["Authorization"] = f"Token {tok}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    started = time.time()
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read()
            status = resp.status
            hdrs = dict(resp.headers.items())
    except urllib.error.HTTPError as e:
        raw = e.read()
        status = e.code
        hdrs = dict(e.headers.items())
    except Exception as e:
        return {"url": url, "error": repr(e), "elapsed_ms": round((time.time() - started) * 1000, 2), "raw": b""}
    return {
        "url": url,
        "status": status,
        "elapsed_ms": round((time.time() - started) * 1000, 2),
        "headers": hdrs,
        "raw": raw,
    }


def save_body(url, raw):
    BODY_DIR.mkdir(parents=True, exist_ok=True)
    path = BODY_DIR / f"{safe_name(url)}.body"
    path.write_bytes(raw)
    return str(path.relative_to(ROOT))


def extract_assets(html, page_url):
    assets = set()
    for pat in [
        r"""<script[^>]+src=["']([^"']+)["']""",
        r"""<link[^>]+href=["']([^"']+)["']""",
    ]:
        for m in re.finditer(pat, html, re.I):
            url = urllib.parse.urljoin(page_url, m.group(1))
            parsed = urllib.parse.urlparse(url)
            if parsed.scheme in {"http", "https"} and parsed.netloc == urllib.parse.urlparse(BASE).netloc:
                if any(url.lower().endswith(ext) or ext in url.lower() for ext in [".js", ".css", "/assets/", "/themes/"]):
                    assets.add(url)
    return sorted(assets)


def find_needles(text):
    lines = text.splitlines()
    matches = []
    for i, line in enumerate(lines, 1):
        low = line.lower()
        if any(n.lower() in low for n in NEEDLES):
            matches.append({"line": i, "text": redact(line[:700])})
            if len(matches) >= 25:
                break
    return matches


def entry_from_fetch(res):
    raw = res.pop("raw", b"")
    text = raw.decode("utf-8", "replace")
    saved = save_body(res.get("url", "unknown"), raw) if raw else ""
    return {
        "url": res.get("url"),
        "status": res.get("status"),
        "error": res.get("error"),
        "elapsed_ms": res.get("elapsed_ms"),
        "content_type": res.get("headers", {}).get("Content-Type", "") if isinstance(res.get("headers"), dict) else "",
        "body_len": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest() if raw else "",
        "body_path": saved,
        "matches": find_needles(text),
        "asset_urls": extract_assets(text, res.get("url", BASE)) if "text/html" in (res.get("headers", {}).get("Content-Type", "") if isinstance(res.get("headers"), dict) else "") else [],
        "preview": redact(text[:300]),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    pages = [BASE + "/challenges", BASE + "/api/v1/challenges/17"]
    entries = []
    asset_urls = set()
    for url in pages:
        e = entry_from_fetch(fetch(url, tok=tok))
        if tok:
            e["token_source"] = f"{source} <redacted:{len(tok)}>"
        entries.append(e)
        asset_urls.update(e.get("asset_urls", []))
    # Keep same-origin asset retrieval bounded.
    for url in sorted(asset_urls)[:30]:
        e = entry_from_fetch(fetch(url, tok=tok))
        if tok:
            e["token_source"] = f"{source} <redacted:{len(tok)}>"
        entries.append(e)
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "entries": entries,
    }
    out = OUT / f"summary-{now_tag()}.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "summary": str(out.relative_to(ROOT)),
        "entries": [
            {
                "url": e["url"],
                "status": e.get("status"),
                "error": e.get("error"),
                "content_type": e.get("content_type"),
                "body_len": e.get("body_len"),
                "matches": e.get("matches", []),
                "asset_count": len(e.get("asset_urls", [])),
                "body_path": e.get("body_path"),
            }
            for e in entries
        ],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
