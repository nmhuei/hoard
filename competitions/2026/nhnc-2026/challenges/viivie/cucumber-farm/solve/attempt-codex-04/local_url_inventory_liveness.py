#!/usr/bin/env python3
"""Inventory chal3 instance URLs in local challenge notes and classify liveness."""
from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "url-inventory-output"
URL_RE = re.compile(r"http://[A-Za-z0-9_.-]*chal3\.teagod\.tech:8001/?")
SKIP_PARTS = {
    "__pycache__",
    "b64-differential-output",
    "selected-b64-payloads",
    "selected-rce-variant-payloads",
    "digest-truncation-payloads",
    "outer-hex-differential-payloads",
    "rce-gadget-output",
}


def text_files() -> list[Path]:
    paths = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        if path.suffix in {".pyc", ".pickle", ".bak", ".ico", ".png", ".jpg", ".jpeg", ".gif"}:
            continue
        paths.append(path)
    return sorted(paths)


def collect_urls() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for path in text_files():
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for url in URL_RE.findall(text):
            base = url.rstrip("/") + "/"
            found.setdefault(base, []).append(str(path.relative_to(ROOT)))
    return found


def fetch(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "codex-cucumber-url-inventory/1.0", "Accept": "*/*"})
    status = None
    body = b""
    err = ""
    final_url = url
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            status = resp.status
            final_url = resp.geturl()
            body = resp.read(250_000)
    except urllib.error.HTTPError as exc:
        status = exc.code
        final_url = exc.geturl()
        body = exc.read(250_000)
        err = f"HTTPError:{exc.code}"
    except Exception as exc:
        err = repr(exc)
    text = body.decode("utf-8", "replace")
    low = text.lower()
    if status == 200 and "actiontoken" in low and "cucumbers" in low:
        cls = "api-state-live"
    elif "ctf-instancer" in low or 'action="/create"' in low:
        cls = "instancer"
    elif "404 page not found" in low:
        cls = "plain-404"
    elif status == 200:
        cls = "http-200"
    else:
        cls = f"http-{status}"
    return {
        "url": url,
        "final_url": final_url,
        "status": status,
        "length": len(body),
        "sha256": hashlib.sha256(body).hexdigest() if body else "",
        "class": cls,
        "error": err,
        "preview": text[:240],
    }


def main() -> int:
    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    found = collect_urls()
    rows = []
    for base, sources in sorted(found.items()):
        root = fetch(base)
        state = fetch(base.rstrip("/") + "/api/state")
        rows.append({"base": base, "sources": sorted(set(sources)), "root": root, "api_state": state})
    live = [row["base"] for row in rows if row["api_state"]["class"] == "api-state-live"]
    summary = {"url_count": len(found), "live": live, "rows": rows}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# local_url_inventory_liveness", "", f"url_count: {len(found)}", f"live: `{live}`", ""]
    for row in rows:
        lines.append(
            f"- `{row['base']}` root={row['root']['class']} state={row['api_state']['class']} "
            f"sources={row['sources'][:5]}"
        )
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if live else 2


if __name__ == "__main__":
    raise SystemExit(main())
