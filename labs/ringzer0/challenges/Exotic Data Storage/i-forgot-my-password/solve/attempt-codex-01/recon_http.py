#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10309/"
OUT = Path(__file__).resolve().parent / "recon"
OUT.mkdir(exist_ok=True)

paths = ["", "robots.txt", ".git/HEAD", "backup", "index.php", "login.php", "reset.php", "forgot.php"]

for path in paths:
    url = urljoin(BASE, path)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 codex-ctf-recon"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            body = r.read()
            status = r.status
            headers = dict(r.headers.items())
    except Exception as exc:
        print(f"{path or '/'} ERROR {exc}")
        continue
    safe = (path or "root").replace("/", "_").replace(".", "_")
    (OUT / f"{safe}.body").write_bytes(body)
    (OUT / f"{safe}.headers").write_text("\n".join(f"{k}: {v}" for k, v in headers.items()))
    print(f"{path or '/'} status={status} bytes={len(body)} type={headers.get('Content-Type')}")
    text = body[:500].decode("utf-8", "replace").replace("\n", "\\n")
    print(f"  {text}")
