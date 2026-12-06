#!/usr/bin/env python3
import datetime as dt
import json
import re
import urllib.error
import urllib.request
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
COMP_DIR = ATTEMPT_DIR.parents[4]
TOKEN_PATH = COMP_DIR / ".token"
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
FLAG_RE = re.compile(r"NHNC\{[^}\s]{1,300}\}")


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(data, limit=1200):
    text = data.decode("utf-8", "replace") if isinstance(data, bytes) else str(data)
    text = re.sub(r"([A-Za-z0-9_-]{32,})", lambda m: f"<redacted:{len(m.group(1))} chars>", text)
    return text[:limit].replace("\r", "\\r").replace("\n", "\\n")


def fetch(path, token):
    url = BASE + path
    req = urllib.request.Request(url, headers={
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Token {token}",
        "User-Agent": UA,
    })
    status = 0
    headers = {}
    body = b""
    err = ""
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            status = resp.status
            headers = dict(resp.headers.items())
            body = resp.read()
    except urllib.error.HTTPError as e:
        status = e.code
        headers = dict(e.headers.items())
        body = e.read()
        err = f"HTTPError:{e.code}"
    except Exception as e:
        err = f"{type(e).__name__}:{e}"
    obj = None
    if body[:1] in (b"{", b"["):
        try:
            obj = json.loads(body.decode("utf-8"))
        except Exception:
            obj = None
    return {
        "path": path,
        "status": status,
        "headers": headers,
        "preview": compact(body),
        "json": obj,
        "error": err,
        "flags": sorted(set(FLAG_RE.findall(body.decode("utf-8", "replace")))),
    }


def main():
    token = TOKEN_PATH.read_text(encoding="utf-8").strip()
    outdir = ATTEMPT_DIR / "ctfd-refresh-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    paths = [
        "/api/v1/users/me",
        "/api/v1/challenges",
        "/api/v1/challenges/17",
        "/api/v1/hints",
        "/api/v1/challenges/17/hints",
        "/api/v1/files",
    ]
    records = [fetch(path, token) for path in paths]
    (outdir / "summary.json").write_text(json.dumps({
        "base": BASE,
        "token": f"<redacted:{len(token)} chars>",
        "records": records,
    }, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    challenge = next((r.get("json") for r in records if r["path"] == "/api/v1/challenges/17"), None)
    print(json.dumps({
        "outdir": str(outdir),
        "statuses": {r["path"]: r["status"] for r in records},
        "errors": {r["path"]: r["error"] for r in records if r["error"]},
        "flags": sorted(set(flag for r in records for flag in r["flags"])),
        "challenge_data": challenge.get("data") if isinstance(challenge, dict) else None,
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if any(r["flags"] for r in records) else 2


if __name__ == "__main__":
    raise SystemExit(main())
