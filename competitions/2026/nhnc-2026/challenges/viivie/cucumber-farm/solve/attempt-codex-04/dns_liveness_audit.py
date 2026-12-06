#!/usr/bin/env python3
"""DNS-aware liveness classifier for locally recorded chal3 challenge hosts."""
from __future__ import annotations

import hashlib
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "dns-liveness-output"
URL_RE = re.compile(r"https?://[A-Za-z0-9.-]+\.chal3\.teagod\.tech:8001/?")


def discover_urls() -> list[str]:
    urls = set()
    for path in [ROOT / "solve" / "INBOX.md", HERE / "findings.md"]:
        if path.exists():
            urls.update(URL_RE.findall(path.read_text(encoding="utf-8", errors="replace")))
    for path in HERE.rglob("*.md"):
        urls.update(URL_RE.findall(path.read_text(encoding="utf-8", errors="replace")))
    normalized = []
    for url in urls:
        normalized.append(url.rstrip("/") + "/")
    return sorted(set(normalized))


def resolve(host: str) -> list[str]:
    try:
        infos = socket.getaddrinfo(host, 8001, proto=socket.IPPROTO_TCP)
    except OSError:
        return []
    addrs = []
    for info in infos:
        addrs.append(info[4][0])
    return sorted(set(addrs))


def fetch(url: str, path: str, timeout: float = 6.0) -> dict:
    full = urllib.parse.urljoin(url, path.lstrip("/"))
    req = urllib.request.Request(full, headers={"User-Agent": "codex04-liveness/1.0", "Accept": "*/*"})
    status = None
    headers = {}
    body = b""
    error = ""
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = resp.status
            headers = dict(resp.headers.items())
            body = resp.read(4096)
    except urllib.error.HTTPError as exc:
        status = exc.code
        headers = dict(exc.headers.items())
        body = exc.read(4096)
        error = f"HTTPError:{exc.code}"
    except Exception as exc:
        error = type(exc).__name__ + ":" + str(exc)
    return {
        "path": path,
        "status": status,
        "error": error,
        "headers": headers,
        "body_len": len(body),
        "body_sha256": hashlib.sha256(body).hexdigest(),
        "preview": body[:300].decode("utf-8", "replace"),
    }


def classify(probes: list[dict]) -> str:
    root = next((p for p in probes if p["path"] == "/"), {})
    state = next((p for p in probes if p["path"] == "/api/state"), {})
    root_text = str(root.get("preview", "")).lower()
    state_text = str(state.get("preview", "")).lower()
    if state.get("status") == 200 and "actiontoken" in state_text.replace("_", "").replace("-", ""):
        return "game-api-live"
    if state.get("status") == 200 and ("cucumbers" in state_text or "action" in state_text):
        return "game-api-possible"
    if "invalid token" in root_text or "<form" in root_text and "token" in root_text:
        return "instancer"
    if state.get("status") == 404 and "404 page not found" in state_text:
        return "no-game-api"
    if root.get("error") and not root.get("status"):
        return "offline"
    return "unknown"


def main() -> int:
    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for url in discover_urls():
        host = urllib.parse.urlparse(url).hostname or ""
        probes = [fetch(url, path) for path in ["/", "/api/state", "/game.js", "/styles.css"]]
        rows.append(
            {
                "url": url,
                "host": host,
                "addresses": resolve(host),
                "class": classify(probes),
                "probes": probes,
            }
        )
    summary = {
        "url_count": len(rows),
        "live_game_urls": [row["url"] for row in rows if row["class"].startswith("game-api")],
        "classes": {},
        "rows": rows,
    }
    for row in rows:
        summary["classes"][row["class"]] = summary["classes"].get(row["class"], 0) + 1
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# dns_liveness_audit", "", f"url_count: {len(rows)}", f"live_game_urls: {summary['live_game_urls']}", "", "classes:"]
    for cls, count in sorted(summary["classes"].items()):
        lines.append(f"- `{cls}`: {count}")
    lines.append("")
    for row in rows:
        lines.append(f"- `{row['url']}` class=`{row['class']}` addrs={row['addresses']}")
        for probe in row["probes"]:
            lines.append(f"  - `{probe['path']}` status={probe['status']} err=`{probe['error']}` preview=`{probe['preview'][:80]}`")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if summary["live_game_urls"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
