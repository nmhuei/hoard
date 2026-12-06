#!/usr/bin/env python3
from pathlib import Path
from urllib.parse import urljoin
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10309/"
OUT = Path(__file__).resolve().parent / "path_probes"
OUT.mkdir(exist_ok=True)

paths = [
    "index.php~", "index.php.bak", "index.php.save", "index.php.swp", "index.php.txt",
    "index.phps", "source", "source.php", "src", "debug", "phpinfo.php", "info.php",
    "config.php", "config.php.bak", "config.inc.php", "db.php", "database.php",
    ".env", "composer.json", "Dockerfile", "README", "README.md",
    "admin", "admin.php", "flag", "flag.txt", "password", "password.txt",
    "api", "api/", "users", "users.php", "reset", "forgot", "forgot_password",
    "memcached", "redis", "mongodb", "couchdb", "riak", "ldap",
]

for path in paths:
    url = urljoin(BASE, path)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 codex-ctf-path-probe"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            body = r.read()
            status = r.status
            ctype = r.headers.get("Content-Type")
    except urllib.error.HTTPError as exc:
        body = exc.read()
        status = exc.code
        ctype = exc.headers.get("Content-Type")
    except Exception as exc:
        print(f"{path}: ERROR {exc}")
        continue
    if status != 404 or len(body) not in (0, 275):
        safe = path.strip("/").replace("/", "_").replace(".", "_") or "root"
        (OUT / f"{safe}.body").write_bytes(body)
        print(f"{path}: status={status} bytes={len(body)} type={ctype}")
        print(body[:300].decode("utf-8", "replace").replace("\n", "\\n"))
