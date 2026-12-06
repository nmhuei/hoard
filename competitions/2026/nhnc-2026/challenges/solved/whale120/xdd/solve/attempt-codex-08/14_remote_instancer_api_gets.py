#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import ssl
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = "https://nhnc-whale.whale-tw.com"
CTX = ssl.create_default_context()


def fetch(path: str) -> dict:
    url = BASE + path
    req = urllib.request.Request(url, headers={"User-Agent": "codex08-instancer-get-inventory"})
    try:
        with urllib.request.urlopen(req, context=CTX, timeout=12) as res:
            body = res.read(1_000_000)
            return {
                "path": path,
                "status": res.status,
                "headers": dict(res.headers),
                "body_text": body.decode("utf-8", "replace"),
                "body_len": len(body),
            }
    except urllib.error.HTTPError as e:
        body = e.read(1_000_000)
        return {
            "path": path,
            "status": e.code,
            "headers": dict(e.headers),
            "body_text": body.decode("utf-8", "replace"),
            "body_len": len(body),
        }


def main() -> int:
    app = fetch("/app.js")
    app_text = app["body_text"]
    (ROOT / "14_remote_app.js").write_text(app_text)
    calls = re.findall(r"api\(([^)]{1,220})\)", app_text)
    methods = re.findall(r"method:\s*['\"]([A-Z]+)['\"]", app_text)
    endpoints = sorted(set(re.findall(r"['\"](/api/[^'\"]+)['\"]", app_text)))
    get_paths = ["/api/health", "/api/challenges", "/api/instances"]
    get_results = [fetch(path) for path in get_paths]
    compact_results = []
    for item in get_results:
        text = item["body_text"]
        try:
            parsed = json.loads(text)
        except Exception:
            parsed = None
        compact_results.append(
            {
                "path": item["path"],
                "status": item["status"],
                "content_type": item["headers"].get("Content-Type", ""),
                "body_len": item["body_len"],
                "json": parsed,
                "body_prefix": text[:1200],
            }
        )
    report = {
        "app_js_len": len(app_text),
        "api_call_exprs": calls,
        "declared_methods": methods,
        "endpoints_in_app_js": endpoints,
        "get_results": compact_results,
        "instance_urls": sorted(set(re.findall(r"https?://[A-Za-z0-9_.:-]+(?:/[-/?#=&%.\w]*)?", json.dumps(compact_results))))[:50],
        "note": "GET-only inventory; no POST /api/pow, /api/instances, start, or stop action performed.",
    }
    (ROOT / "14_remote_instancer_api_gets.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# remote instancer API GET inventory",
        f"app_js_len={len(app_text)}",
        f"endpoints_in_app_js={endpoints}",
        f"declared_methods={methods}",
    ]
    for r in compact_results:
        lines.append(f"{r['path']}: status={r['status']} ct={r['content_type']!r} body={r['body_prefix'][:500]!r}")
    lines.append(f"instance_urls={report['instance_urls']}")
    lines.append(report["note"])
    (ROOT / "14_remote_instancer_api_gets.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
