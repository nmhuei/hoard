#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import struct
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '18080')}"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def req(path_or_url: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    url = path_or_url if path_or_url.startswith("http") else BASE + path_or_url
    r = urllib.request.Request(url, data=data, headers=headers or {})
    try:
        with OPENER.open(r, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(1_000_000)


def create_note(name: bytes, memo: bytes, slot: str) -> str:
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name).encode(),
            b"memo=" + urllib.parse.quote_from_bytes(memo).encode(),
            b"slot=" + urllib.parse.quote(slot).encode(),
        ]
    )
    status, headers, body_bytes = req(
        "/draft.php",
        body,
        {"Content-Type": "application/x-www-form-urlencoded"},
    )
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed status={status} loc={loc!r} body={body_bytes[:120]!r}")
    return loc


class SurfaceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.scripts: list[dict] = []
        self.events: list[dict] = []
        self.js_urls: list[dict] = []
        self.links: list[dict] = []
        self.meta_refresh: list[dict] = []
        self.current_script: dict | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = {k.lower(): v or "" for k, v in attrs}
        if tag.lower() == "script":
            self.current_script = {"attrs": d, "body_prefix": "", "body_len": 0}
            self.scripts.append(self.current_script)
        if tag.lower() == "link":
            self.links.append({"attrs": d})
        if tag.lower() == "meta" and d.get("http-equiv", "").lower() == "refresh":
            self.meta_refresh.append({"attrs": d})
        for k, v in d.items():
            if k.startswith("on"):
                self.events.append({"tag": tag, "attr": k, "value": v[:200]})
            if v.lower().startswith("javascript:"):
                self.js_urls.append({"tag": tag, "attr": k, "value": v[:200]})

    def handle_data(self, data: str) -> None:
        if self.current_script is not None:
            self.current_script["body_len"] += len(data)
            if len(self.current_script["body_prefix"]) < 300:
                self.current_script["body_prefix"] += data[: 300 - len(self.current_script["body_prefix"])]

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script":
            self.current_script = None


def analyze_route(label: str, path: str) -> dict:
    status, headers, body = req(path)
    content_type = headers.get("Content-Type", "")
    text = body.decode("utf-8", "replace")
    parser = SurfaceParser()
    if "html" in content_type or text.lstrip().lower().startswith("<!doctype") or "<html" in text[:500].lower():
        parser.feed(text)
    return {
        "label": label,
        "path": path,
        "status": status,
        "content_type": content_type,
        "csp": headers.get("Content-Security-Policy", ""),
        "x_content_type_options": headers.get("X-Content-Type-Options", ""),
        "script_count": len(parser.scripts),
        "scripts": parser.scripts,
        "event_handler_attrs": parser.events,
        "javascript_urls": parser.js_urls,
        "links": parser.links,
        "meta_refresh": parser.meta_refresh,
        "service_worker_strings": [s for s in ["serviceWorker", "register(", "importScripts", "workbox"] if s in text],
        "dom_reparse_strings": [s for s in ["innerHTML", "insertAdjacentHTML", "DOMParser", "template"] if s in text],
        "body_prefix": text[:600],
    }


def main() -> int:
    normal_loc = create_note(b"codex08 route crawl", b"memo", "codex08-route-normal")
    carry_loc = create_note(b"''''" + struct.pack("<H", 0x1800), b"", "codex08-route-carry")
    carry_loc = carry_loc + "&" + urllib.parse.urlencode({"carry": '<a id="codex08RouteLink" name="codex08RouteLink" href="/drop.php?slot=codex08-route">x</a>'})
    routes = [
        ("index", "/"),
        ("drop_empty", "/drop.php?slot=codex08-route"),
        ("normal_view", normal_loc),
        ("carry_view", carry_loc),
        ("stylesheet", "/assets/app.css"),
        ("draft_get_redirect", "/draft.php"),
        ("missing_view_404", "/view.php?id=00000000000000000000000000000000"),
    ]
    results = [analyze_route(label, path) for label, path in routes]
    report = {
        "base": BASE,
        "routes": results,
        "totals": {
            "script_count": sum(r["script_count"] for r in results),
            "event_handler_attrs": sum(len(r["event_handler_attrs"]) for r in results),
            "javascript_urls": sum(len(r["javascript_urls"]) for r in results),
            "meta_refresh": sum(len(r["meta_refresh"]) for r in results),
            "service_worker_string_routes": [r["label"] for r in results if r["service_worker_strings"]],
            "dom_reparse_string_routes": [r["label"] for r in results if r["dom_reparse_strings"]],
        },
    }
    (ROOT / "05_route_script_surface_crawl.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# route script surface crawl", f"base={BASE}"]
    for r in results:
        lines.append(
            f"{r['label']}: status={r['status']} ct={r['content_type']!r} scripts={r['script_count']} "
            f"events={len(r['event_handler_attrs'])} js_urls={len(r['javascript_urls'])} "
            f"meta_refresh={len(r['meta_refresh'])} reparse={r['dom_reparse_strings']}"
        )
    lines.append("totals=" + json.dumps(report["totals"], sort_keys=True))
    (ROOT / "05_route_script_surface_crawl.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
