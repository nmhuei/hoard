#!/usr/bin/env python3
"""Check known cucumber-farm instance hosts for a live game surface.

This is intentionally narrow: no platform login, no token use, and no broad
host discovery. It only revisits instance URLs already recorded in the local
challenge notes and classifies a small set of challenge-owned paths.
"""

from __future__ import annotations

import hashlib
import json
import re
import socket
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener

OUT = Path(__file__).resolve().parent
BODIES = OUT / "instance_liveness_bodies"
BODIES.mkdir(exist_ok=True)

BASES = [
    "http://chal3.teagod.tech:8001",
    "http://b722f3b52ca342aabdb6a6ba9c2ebe490.chal3.teagod.tech:8001",
    "http://0581bf3c71cb4601a2010860c8e3ba490.chal3.teagod.tech:8001",
    "http://3fde99a1e0bf4be8ba3de33d3a6265e50.chal3.teagod.tech:8001",
]

PATHS = [
    "/",
    "/api/state",
    "/game.js",
    "/styles.css",
    "/.history",
    "/robots.txt",
    "/Mutsumi.ico",
    "/app.py",
]

USER_AGENT = "Mozilla/5.0 cucumber-farm-codex-liveness/1.0"
FLAG_RE = re.compile(rb"\b(?:NHNC|grey)\{[^}\r\n]{1,160}\}", re.I)


@dataclass
class Row:
    base: str
    path: str
    status: int | None
    content_type: str
    length: int
    sha256: str
    classification: str
    saved: str | None
    flags: list[str]
    error: str


def safe_name(base: str, path: str) -> str:
    raw = base.replace("http://", "").replace("https://", "") + "_" + path
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", raw).strip("_")[:180] or "body"


def classify(status: int | None, ctype: str, body: bytes) -> str:
    if status is None:
        return "error"
    text = body[:80_000].decode("utf-8", "replace")
    low = text.lower()
    if FLAG_RE.search(body):
        return "flag"
    if "ctf-instancer" in low or 'action="/create"' in low:
        return "instancer"
    if "cucumberbutton" in low or "redeemcodeinput" in low or "mutsumi farm" in low:
        return "game-html"
    if "let actiontoken" in low or "/api/redeem-code" in low:
        return "game-js"
    if "創建遊戲" in text or "/data 參數" in text:
        return "history"
    if status == 200 and ("def " in low or "from flask" in low or "pickle" in low):
        return "source-like"
    if status == 200 and (ctype.startswith("application/json") or text.lstrip().startswith(("{", "["))):
        return "json"
    if status == 404:
        return "404"
    if status >= 500:
        return "5xx"
    if status == 200:
        return "other-200"
    return f"http-{status}"


def fetch(opener, base: str, path: str) -> Row:
    url = base.rstrip("/") + path
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    try:
        with opener.open(req, timeout=10) as resp:
            body = resp.read(500_000)
            status = resp.status
            ctype = resp.headers.get("Content-Type", "")
            err = ""
    except HTTPError as exc:
        body = exc.read(200_000)
        status = exc.code
        ctype = exc.headers.get("Content-Type", "")
        err = ""
    except (URLError, TimeoutError, OSError, socket.timeout) as exc:
        body = b""
        status = None
        ctype = ""
        err = repr(exc)

    digest = hashlib.sha256(body).hexdigest() if body else ""
    cls = classify(status, ctype, body)
    flags = [m.decode("utf-8", "replace") for m in FLAG_RE.findall(body)]
    saved = None
    if body and cls not in {"404", "error"}:
        dst = BODIES / f"{safe_name(base, path)}.body"
        dst.write_bytes(body)
        saved = str(dst.relative_to(OUT))
    return Row(base, path, status, ctype, len(body), digest, cls, saved, flags, err)


def main() -> None:
    bases = sys.argv[1:] or BASES
    opener = build_opener()
    rows = [fetch(opener, base.rstrip("/"), path) for base in bases for path in PATHS]

    (OUT / "instance_liveness_check.json").write_text(
        json.dumps([asdict(r) for r in rows], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    lines = ["# Instance liveness check", "", f"Hosts checked: {len(bases)}", ""]
    for base in bases:
        lines.append(f"## {base}")
        for r in [row for row in rows if row.base == base.rstrip("/")]:
            lines.append(
                f"- `{r.path}` status={r.status} len={r.length} "
                f"class={r.classification} sha256={r.sha256[:16]} saved={r.saved} flags={r.flags}"
            )
        lines.append("")

    live = sorted({r.base for r in rows if r.classification in {"game-html", "game-js", "history", "json", "source-like", "flag"}})
    instancers = sorted({r.base for r in rows if r.classification == "instancer"})
    lines.append(f"Live game-like hosts: {live}")
    lines.append(f"Instancer hosts: {instancers}")
    (OUT / "instance_liveness_check.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    for r in rows:
        print(
            f"{r.base} {r.path:12s} status={r.status} len={r.length:6d} "
            f"class={r.classification} sha256={r.sha256[:16]} saved={r.saved}"
        )
    print(f"Wrote {OUT / 'instance_liveness_check.json'}")
    print(f"Wrote {OUT / 'instance_liveness_check.md'}")


if __name__ == "__main__":
    main()
