#!/usr/bin/env python3
"""Spawn a cucumber-farm instance through the challenge instancer.

The NHNC token is accepted only via the NHNC_TOKEN environment variable. The
token is never printed and every saved instancer response is token-redacted.
"""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import socket
import sys
import time
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.error import HTTPError, URLError

OUT = Path(__file__).resolve().parent
BODIES = OUT / "spawn_instance_bodies"
BODIES.mkdir(exist_ok=True)

INSTANCER = "http://chal3.teagod.tech:8001"
USER_AGENT = "codex-cucumber-farm-spawn/1.0"
CHECK_PATHS = ["/", "/api/state", "/game.js", "/styles.css", "/.history", "/app.py"]


@dataclass
class Probe:
    base: str
    path: str
    status: int | None
    length: int
    sha256: str
    classification: str
    saved: str | None
    error: str


def redact(text: str, token: str) -> str:
    redacted = text.replace(token, "[REDACTED_TOKEN]")
    # Defensive masking in case an error page reflects a token-like value with
    # minor HTML escaping or quoting changes.
    if token:
        redacted = redacted.replace(html.escape(token), "[REDACTED_TOKEN]")
    return redacted


def opener_request(opener, url: str, data: dict[str, str] | None = None) -> tuple[str, int | None, dict[str, str], bytes, str]:
    encoded = None
    method = "GET"
    if data is not None:
        encoded = urllib.parse.urlencode(data).encode()
        method = "POST"
    req = urllib.request.Request(
        url,
        data=encoded,
        method=method,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "*/*",
            "Content-Type": "application/x-www-form-urlencoded" if encoded is not None else "text/plain",
        },
    )
    try:
        with opener.open(req, timeout=25) as resp:
            return resp.geturl(), resp.status, dict(resp.headers), resp.read(500_000), ""
    except HTTPError as exc:
        return exc.geturl(), exc.code, dict(exc.headers), exc.read(500_000), ""
    except (URLError, TimeoutError, OSError, socket.timeout) as exc:
        return url, None, {}, b"", repr(exc)


def classify(status: int | None, body: bytes) -> str:
    if status is None:
        return "error"
    text = body[:80_000].decode("utf-8", "replace")
    low = text.lower()
    if re.search(r"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}", text, re.I):
        return "flag"
    if "ctf-instancer" in low or 'action="/create"' in low:
        return "instancer"
    if "cucumberbutton" in low or "redeemcodeinput" in low or "mutsumi farm" in low:
        return "game-html"
    if "let actiontoken" in low or "/api/redeem-code" in low:
        return "game-js"
    if "創建遊戲" in text or "/data 參數" in text:
        return "history"
    if status == 200 and ("from flask" in low or "def " in low or "pickle" in low):
        return "source-like"
    if status == 200 and text.lstrip().startswith(("{", "[")):
        return "json"
    if status == 404:
        return "404"
    if status >= 500:
        return "5xx"
    if status == 200:
        return "other-200"
    return f"http-{status}"


def safe_name(base: str, path: str) -> str:
    raw = base.replace("http://", "").replace("https://", "") + "_" + path
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", raw).strip("_")[:180] or "body"


def probe_base(opener, base: str) -> list[Probe]:
    rows: list[Probe] = []
    for path in CHECK_PATHS:
        url, status, headers, body, err = opener_request(opener, base.rstrip("/") + path)
        digest = hashlib.sha256(body).hexdigest() if body else ""
        cls = classify(status, body)
        saved = None
        if body and cls not in {"404", "error"}:
            dst = BODIES / f"{safe_name(base, path)}.body"
            dst.write_bytes(body)
            saved = str(dst.relative_to(OUT))
        rows.append(Probe(base, path, status, len(body), digest, cls, saved, err))
    return rows


def extract_urls(text: str) -> list[str]:
    text = html.unescape(text)
    urls = re.findall(r"https?://[A-Za-z0-9_.:-]+/?", text)
    filtered = []
    for url in urls:
        u = url.rstrip("/")
        if "github.com" in u:
            continue
        if u == INSTANCER:
            continue
        if u not in filtered:
            filtered.append(u)
    return filtered


def main() -> None:
    token = os.environ.get("NHNC_TOKEN", "").strip()
    if not token:
        raise SystemExit("NHNC_TOKEN env var is required; refusing to run without it")

    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
    root_url, root_status, root_headers, root_body, root_err = opener_request(opener, INSTANCER + "/")
    (OUT / "spawn_root_redacted.html").write_text(redact(root_body.decode("utf-8", "replace"), token), encoding="utf-8")

    create_url, create_status, create_headers, create_body, create_err = opener_request(
        opener,
        INSTANCER.rstrip("/") + "/create",
        {"token": token, "captcha": ""},
    )
    create_text = create_body.decode("utf-8", "replace")
    (OUT / "spawn_create_response_redacted.html").write_text(redact(create_text, token), encoding="utf-8")

    urls = extract_urls(create_text)
    probes: list[Probe] = []
    for url in urls[:6]:
        # Give the spawned container a short readiness window.
        for _ in range(4):
            rows = probe_base(opener, url)
            probes.extend(rows)
            if any(r.classification in {"game-html", "game-js", "history", "json", "source-like", "flag"} for r in rows):
                break
            time.sleep(2)

    summary = {
        "instancer": INSTANCER,
        "root": {"url": root_url, "status": root_status, "error": root_err, "length": len(root_body)},
        "create": {"url": create_url, "status": create_status, "error": create_err, "length": len(create_body)},
        "candidate_urls": urls,
        "probes": [asdict(p) for p in probes],
    }
    (OUT / "spawn_cucumber_instance.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# Spawn cucumber instance",
        "",
        f"Instancer: `{INSTANCER}`",
        f"Root status: {root_status} err={root_err!r} len={len(root_body)}",
        f"Create status: {create_status} err={create_err!r} len={len(create_body)}",
        f"Candidate URLs: {urls}",
        "",
    ]
    for row in probes:
        lines.append(
            f"- `{row.base}{row.path}` status={row.status} len={row.length} "
            f"class={row.classification} sha256={row.sha256[:16]} saved={row.saved} err={row.error!r}"
        )
    live = sorted({r.base for r in probes if r.classification in {"game-html", "game-js", "history", "json", "source-like", "flag"}})
    lines.append("")
    lines.append(f"Live game-like hosts: {live}")
    (OUT / "spawn_cucumber_instance.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines))
    if not urls:
        sys.exit(2)


if __name__ == "__main__":
    main()
