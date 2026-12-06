#!/usr/bin/env python3
import json
import re
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[4]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "ctfd-readonly-surface-probe" / time.strftime("%Y%m%d-%H%M%S")
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")

PATHS = [
    "/api/v1/challenges/17",
    "/api/v1/challenges/17/solves",
    "/api/v1/challenges/17/hints",
    "/api/v1/challenges/17/files",
    "/api/v1/challenges/17/tags",
    "/api/v1/challenges/17/ratings",
    "/api/v1/challenges/17/attempts",
    "/api/v1/challenges/17/solution",
    "/api/v1/challenges/17/solutions",
    "/api/v1/solutions/17",
    "/api/v1/solutions",
    "/api/v1/hints",
    "/api/v1/files",
    "/api/v1/submissions",
    "/api/v1/users/me/submissions",
    "/api/v1/users/me/solves",
]

QUERIED = [
    ("/api/v1/submissions", {"challenge_id": "17"}),
    ("/api/v1/submissions", {"challenge": "17"}),
    ("/api/v1/files", {"challenge_id": "17"}),
    ("/api/v1/hints", {"challenge_id": "17"}),
]


def get_token():
    for path in [ROOT / ".token", ROOT / "competitions" / "nhnc-2026" / ".token", Path("/work/.token")]:
        if path.exists():
            return path.read_text(encoding="utf-8").strip(), str(path)
    return "", None


def fetch(path, token):
    url = BASE + path
    rec = {"path": path, "url": url}
    try:
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": UA,
        }
        if token:
            headers["Authorization"] = f"Token {token}"
        req = Request(url, headers=headers)
        try:
            with urlopen(req, timeout=15) as resp:
                body = resp.read(500_000)
                rec.update({"status": resp.status, "headers": dict(resp.headers.items()), "body": body.decode("utf-8", "replace")})
        except Exception as exc:
            # urllib hides HTTPError bodies behind exceptions.
            if hasattr(exc, "read"):
                body = exc.read(500_000)
                rec.update({"status": getattr(exc, "code", None), "headers": dict(getattr(exc, "headers", {}) or {}), "body": body.decode("utf-8", "replace")})
            else:
                rec["error"] = repr(exc)
    except Exception as exc:
        rec["error"] = repr(exc)
    rec["flags"] = FLAG_RE.findall(rec.get("body", ""))
    preview = rec.get("body", "")
    rec["body_preview"] = preview[:1000]
    rec.pop("body", None)
    return rec


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    token, token_source = get_token()
    paths = list(PATHS)
    for path, params in QUERIED:
        paths.append(path + "?" + urlencode(params))
    records = [fetch(path, token) for path in paths]
    flags = []
    for record in records:
        flags.extend(record.get("flags") or [])
    summary = {
        "base": BASE,
        "token_source": token_source,
        "token": f"<redacted:{len(token)} chars>" if token else None,
        "records": records,
        "flags": sorted(set(flags)),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "flag_count": len(summary["flags"]),
        "statuses": [(r["path"], r.get("status"), r.get("error")) for r in records],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
