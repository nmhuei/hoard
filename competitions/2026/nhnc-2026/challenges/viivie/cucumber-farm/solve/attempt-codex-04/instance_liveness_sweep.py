#!/usr/bin/env python3
"""Bounded liveness check for already-recorded cucumber-farm chal3 hosts."""
from __future__ import annotations

import hashlib
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "liveness-output"
PATHS = ["/", "/api/state", "/game.js", "/styles.css", "/.history"]


@dataclass
class Probe:
    base: str
    path: str
    status: int | None
    length: int
    sha256: str
    classification: str
    error: str
    preview: str


def classify(status: int | None, body: bytes) -> str:
    if status is None:
        return "transport-error"
    text = body[:100_000].decode("utf-8", "replace")
    low = text.lower()
    if "actiontoken" in low and "cucumbers" in low:
        return "api-state"
    if "cucumberbutton" in low or "mutsumi farm" in low:
        return "game-html"
    if "/api/load" in low and "actiontoken" in low:
        return "game-js"
    if "ctf-instancer" in low or 'action="/create"' in low:
        return "instancer"
    if "404 page not found" in low:
        return "plain-404"
    if status == 404:
        return "404"
    if status >= 500:
        return "5xx"
    return f"http-{status}"


def request(url: str) -> tuple[int | None, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "codex-cucumber-farm-liveness/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, resp.read(400_000), ""
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read(400_000), f"HTTPError:{exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError, socket.timeout) as exc:
        return None, b"", repr(exc)


def collect_hosts() -> list[str]:
    text = ""
    for path in [ROOT / "README.md", ROOT / "solve" / "INBOX.md"]:
        if path.exists():
            text += "\n" + path.read_text(encoding="utf-8", errors="replace")
    for path in (ROOT / "solve").glob("attempt-*/*"):
        if path.is_file() and path.suffix in {".md", ".txt", ".log", ".json", ".py"}:
            try:
                text += "\n" + path.read_text(encoding="utf-8", errors="replace")[:400_000]
            except Exception:
                pass
    urls = re.findall(r"https?://[A-Za-z0-9_.-]+\.chal3\.teagod\.tech:8001/?|http://chal3\.teagod\.tech:8001/?", text)
    out = []
    for url in urls:
        base = url.rstrip("/") + "/"
        if base not in out:
            out.append(base)
    return out


def main() -> int:
    run_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    hosts = collect_hosts()
    rows: list[Probe] = []
    for base in hosts:
        for path in PATHS:
            url = urllib.parse.urljoin(base, path.lstrip("/"))
            status, body, err = request(url)
            rows.append(
                Probe(
                    base=base,
                    path=path,
                    status=status,
                    length=len(body),
                    sha256=hashlib.sha256(body).hexdigest() if body else "",
                    classification=classify(status, body),
                    error=err,
                    preview=body[:220].decode("utf-8", "replace"),
                )
            )
    live = sorted({r.base for r in rows if r.classification in {"api-state", "game-html", "game-js"}})
    summary = {"hosts": hosts, "rows": [asdict(r) for r in rows], "live_game_hosts": live}
    (run_dir / "liveness.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# instance_liveness_sweep", "", f"hosts: {len(hosts)}", f"live_game_hosts: {live}", ""]
    for r in rows:
        lines.append(f"- `{r.base}{r.path.lstrip('/')}` status={r.status} class={r.classification} len={r.length} err={r.error!r}")
    (run_dir / "liveness.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if live else 2


if __name__ == "__main__":
    raise SystemExit(main())
