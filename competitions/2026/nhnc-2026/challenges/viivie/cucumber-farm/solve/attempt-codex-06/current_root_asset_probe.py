#!/usr/bin/env python3
import hashlib
import html
import json
import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "current-root-asset-probe" / time.strftime("%Y%m%d-%H%M%S")
BASES = [
    "http://chal3.teagod.tech:8001/",
    "http://b722f3b52ca342aabdb6a6ba9c2ebe490.chal3.teagod.tech:8001/",
    "http://0581bf3c71cb4601a2010860c8e3ba490.chal3.teagod.tech:8001/",
]
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")
LINK_RE = re.compile(r"""(?:href|src)\s*=\s*["']([^"'#]+)["']""", re.I)
COMMENT_RE = re.compile(r"<!--(.*?)-->", re.S)


def fetch(url, timeout=10):
    rec = {"url": url}
    try:
        req = Request(url, headers={"User-Agent": "attempt-codex-06-root-asset/1.0"})
        with urlopen(req, timeout=timeout) as resp:
            body = resp.read(1_000_000)
            text = body.decode("utf-8", "replace")
            rec.update({
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "sha256": hashlib.sha256(body).hexdigest(),
                "size": len(body),
                "text_preview": text[:1000],
                "flags": FLAG_RE.findall(text),
                "comments": [html.unescape(c.strip())[:500] for c in COMMENT_RE.findall(text)[:20]],
                "links": [],
            })
            if (resp.headers.get("Content-Type") or "").startswith("text/html"):
                links = []
                parsed_base = urlparse(url)
                for raw in LINK_RE.findall(text):
                    full = urljoin(url, html.unescape(raw))
                    parsed = urlparse(full)
                    if parsed.scheme in {"http", "https"} and parsed.netloc == parsed_base.netloc:
                        links.append(full)
                rec["links"] = sorted(set(links))[:30]
                (OUT / f"{hashlib.sha256(url.encode()).hexdigest()[:12]}.html").write_text(text, encoding="utf-8")
            else:
                (OUT / f"{hashlib.sha256(url.encode()).hexdigest()[:12]}.bin").write_bytes(body)
    except Exception as exc:
        rec["error"] = repr(exc)
    return rec


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    roots = [fetch(base) for base in BASES]
    asset_urls = []
    for rec in roots:
        asset_urls.extend(rec.get("links") or [])
    assets = [fetch(url) for url in sorted(set(asset_urls))[:60]]
    flags = []
    for rec in roots + assets:
        flags.extend(rec.get("flags") or [])
    summary = {
        "bases": BASES,
        "roots": roots,
        "assets": assets,
        "flags": sorted(set(flags)),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "root_count": len(roots),
        "asset_count": len(assets),
        "flag_count": len(summary["flags"]),
        "root_statuses": [(r.get("url"), r.get("status"), r.get("error")) for r in roots],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
