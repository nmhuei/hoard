#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


BASE = "http://challenges.ringzer0ctf.com:10346/"
OUT = Path(__file__).resolve().parent / "probe_download_output"


def get(path: str) -> tuple[int, dict[str, str], bytes]:
    req = Request(BASE.rstrip("/") + "/" + path.lstrip("/"), headers={"User-Agent": "codex-ctf-download/1.0"})
    try:
        with urlopen(req, timeout=15) as resp:
            return resp.status, dict(resp.headers.items()), resp.read()
    except HTTPError as exc:
        return exc.code, dict(exc.headers.items()), exc.read()


def main() -> int:
    OUT.mkdir(exist_ok=True)
    paths = [
        "/h0h0h0/mkgf",
        "/h0h0h0/mkgf.c",
        "/h0h0h0/mkgf.php",
        "/h0h0h0/",
        "/h0h0h0",
        "/h0h0h0.tar.gz",
        "/backup.tar.gz",
        "/www.tar.gz",
        "/.git/HEAD",
        "/make.php~",
        "/make.php.bak",
        "/index.php~",
    ]
    for path in paths:
        status, headers, body = get(path)
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", path.strip("/") or "root")
        (OUT / safe).write_bytes(body)
        print(f"=== {path} ===")
        print(f"status={status} len={len(body)} type={headers.get('Content-Type','')} sha256={hashlib.sha256(body).hexdigest()}")
        print(body[:160].decode("utf-8", "replace"))
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
