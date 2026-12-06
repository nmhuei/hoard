#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import ssl
import hashlib
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urljoin


ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "instancer_readonly_probe"
BASE = "https://nhnc-whale.whale-tw.com/"


def fetch(url: str, timeout: float = 12.0) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "codex-whcms-readonly/1.0"})
    started = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context()) as resp:
            body = resp.read(300000)
            name = hashlib.sha256(url.encode()).hexdigest()[:16] + ".body"
            (OUT / name).write_bytes(body)
            return {
                "url": url,
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body_len": len(body),
                "body_file": name,
                "body_prefix": body[:2000].decode("utf-8", "replace"),
                "elapsed": time.time() - started,
                "error": "",
            }
    except urllib.error.HTTPError as exc:
        body = exc.read(100000)
        name = hashlib.sha256(url.encode()).hexdigest()[:16] + ".body"
        (OUT / name).write_bytes(body)
        return {
            "url": url,
            "status": exc.code,
            "headers": dict(exc.headers.items()),
            "body_len": len(body),
            "body_file": name,
            "body_prefix": body[:2000].decode("utf-8", "replace"),
            "elapsed": time.time() - started,
            "error": "",
        }
    except Exception as exc:
        return {
            "url": url,
            "status": None,
            "headers": {},
            "body_len": 0,
            "body_file": "",
            "body_prefix": "",
            "elapsed": time.time() - started,
            "error": repr(exc),
        }


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    seed_paths = [
        "/",
        "/app.js",
        "/api/health",
        "/api/challenges",
        "/api/instances",
        "/api/pow",
        "/favicon.ico",
    ]
    rows = [fetch(urljoin(BASE, p.lstrip("/"))) for p in seed_paths]
    discovered: set[str] = set()
    for row in rows:
        text = row["body_prefix"]
        for m in re.finditer(r"""["'](/api/[A-Za-z0-9_./?=&:-]+)["']""", text):
            discovered.add(m.group(1))
        for m in re.finditer(r"""https?://[^"' <>()]+""", text):
            discovered.add(m.group(0))
    extra_rows = []
    for item in sorted(discovered):
        if item.startswith("/api/") and item not in seed_paths:
            extra_rows.append(fetch(urljoin(BASE, item.lstrip("/"))))
    rows.extend(extra_rows)
    report = {
        "approach": "Read-only instancer surface map: fetch static client and documented API endpoints without starting instances or sending PoW/solve traffic.",
        "base": BASE,
        "rows": rows,
        "discovered": sorted(discovered),
    }
    interesting_terms = ["instance", "pow", "challenge", "url", "port", "whale", "flag", "NHNC", "api"]
    summary = {
        "base": BASE,
        "row_count": len(rows),
        "statuses": {row["url"]: row["status"] for row in rows},
        "errors": {row["url"]: row["error"] for row in rows if row["error"]},
        "discovered": sorted(discovered),
        "interesting_hits": {
            row["url"]: [term for term in interesting_terms if term.lower() in row["body_prefix"].lower()]
            for row in rows
            if any(term.lower() in row["body_prefix"].lower() for term in interesting_terms)
        },
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
