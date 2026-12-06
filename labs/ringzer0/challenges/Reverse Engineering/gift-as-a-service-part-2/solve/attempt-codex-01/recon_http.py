#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


BASE = "http://challenges.ringzer0ctf.com:10346/"
OUT = Path(__file__).resolve().parent / "recon_http_output"


def fetch(path: str) -> dict:
    url = BASE.rstrip("/") + "/" + path.lstrip("/")
    req = Request(url, headers={"User-Agent": "codex-ctf-recon/1.0"})
    try:
        with urlopen(req, timeout=15) as resp:
            body = resp.read()
            headers = dict(resp.headers.items())
            status = resp.status
    except HTTPError as exc:
        body = exc.read()
        headers = dict(exc.headers.items())
        status = exc.code
    return {
        "url": url,
        "status": status,
        "headers": headers,
        "length": len(body),
        "sha256": hashlib.sha256(body).hexdigest(),
        "body": body.decode("utf-8", "replace"),
    }


def main() -> int:
    OUT.mkdir(exist_ok=True)
    paths = [
        "",
        "index.php",
        "make.php",
        "robots.txt",
        "favicon.ico",
        "gift",
        "gift.php",
        "css/carousel.css",
        "js/bootstrap.min.js",
    ]
    summary = []
    for path in paths:
        result = fetch(path)
        safe = "root" if path == "" else re.sub(r"[^A-Za-z0-9_.-]+", "_", path)
        (OUT / f"{safe}.txt").write_text(result["body"], encoding="utf-8")
        summary.append({k: v for k, v in result.items() if k != "body"})
        print(f"=== {path or '/'} ===")
        print(json.dumps(summary[-1], indent=2, sort_keys=True))
        preview = result["body"][:1000]
        print(preview)
        print()
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
