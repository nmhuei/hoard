#!/usr/bin/env python3
import datetime as dt
import json
import re
import urllib.parse
import urllib.request
import urllib.error
from pathlib import Path


ATTEMPT_DIR = Path(__file__).resolve().parent
COMP_DIR = ATTEMPT_DIR.parents[4]
TOKEN = (COMP_DIR / ".token").read_text(encoding="utf-8").strip()
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
FLAG_RE = re.compile(r"NHNC\{[^}\s]{1,300}\}")


def stamp():
    return dt.datetime.utcnow().strftime("%Y%m%d-%H%M%S")


def compact(data, limit=1000):
    text = data.decode("utf-8", "replace") if isinstance(data, bytes) else str(data)
    return re.sub(r"([A-Za-z0-9_-]{32,})", lambda m: f"<redacted:{len(m.group(1))} chars>", text[:limit]).replace("\n", "\\n")


def fetch(path):
    req = urllib.request.Request(BASE + path, headers={
        "Authorization": f"Token {TOKEN}",
        "Accept": "application/json",
        "Content-Type": "application/json",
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
    outdir = ATTEMPT_DIR / "ctfd-submission-history-probe" / stamp()
    outdir.mkdir(parents=True, exist_ok=True)
    queries = [
        "/api/v1/submissions?challenge_id=17",
        "/api/v1/submissions?challenge=17",
        "/api/v1/submissions?challenge_id=17&type=incorrect",
        "/api/v1/challenges/17/solves",
        "/api/v1/challenges/17/submissions",
    ]
    records = [fetch(path) for path in queries]
    report = {
        "token": f"<redacted:{len(TOKEN)} chars>",
        "records": records,
    }
    (outdir / "summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "outdir": str(outdir),
        "statuses": {r["path"]: r["status"] for r in records},
        "errors": {r["path"]: r["error"] for r in records if r["error"]},
        "flags": sorted(set(flag for r in records for flag in r["flags"])),
        "json_shapes": {r["path"]: list(r["json"].keys()) if isinstance(r["json"], dict) else type(r["json"]).__name__ for r in records},
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if any(r["flags"] for r in records) else 2


if __name__ == "__main__":
    raise SystemExit(main())
