#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ctfd-solver-profiles-probe"
BASE = "https://nhnc.ic3dt3a.org"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/149.0.0.0 Safari/537.36"
)
TEAM_IDS = [488, 339, 153]


def token():
    for p in (Path("/work/.token"), Path(".token")):
        try:
            value = p.read_text().strip()
        except OSError:
            continue
        if value.startswith("ctfd_"):
            return str(p), value
    return None, None


def redact(text):
    if text is None:
        return text
    text = str(text)
    text = re.sub(r"NHNC\{[^}\r\n]{1,220}\}", "<redacted-flag-like>", text)
    return re.sub(r"(ctfd_)[0-9a-f]{48,}", r"\1<redacted>", text)


def request(path, tok):
    headers = {
        "User-Agent": UA,
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": "Token " + tok,
    }
    req = urllib.request.Request(BASE + path, headers=headers, method="GET")
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read()
            status = resp.status
            hdrs = dict(resp.headers.items())
    except urllib.error.HTTPError as e:
        raw = e.read()
        status = e.code
        hdrs = dict(e.headers.items())
    except Exception as e:
        return {"path": path, "error": repr(e), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    parsed = None
    try:
        parsed = json.loads(text)
    except Exception:
        pass
    return {
        "path": path,
        "status": status,
        "elapsed_ms": round((time.time() - start) * 1000, 2),
        "content_type": hdrs.get("Content-Type", ""),
        "body_len": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "json": parsed,
        "preview": redact(text[:600]),
    }


def focus(entry):
    parsed = entry.get("json")
    data = parsed.get("data") if isinstance(parsed, dict) else None
    if not isinstance(data, dict):
        return None
    return {k: data.get(k) for k in ("id", "name", "website", "affiliation", "country", "place", "score", "bracket") if k in data}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    entries = [request(f"/api/v1/teams/{team_id}", tok) for team_id in TEAM_IDS]
    safe_entries = []
    for entry in entries:
        item = dict(entry)
        if "json" in item:
            item["json"] = json.loads(redact(json.dumps(item["json"], ensure_ascii=False)))
        safe_entries.append(item)
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "purpose": "read-only public profiles for teams listed by /api/v1/challenges/17/solves; looking only for website/writeup links",
        "token_source": f"{source} <redacted:{len(tok)}>" if tok else None,
        "entries": safe_entries,
        "compact": [
            {
                "path": e.get("path"),
                "status": e.get("status"),
                "error": e.get("error"),
                "focus": focus(e),
                "preview": e.get("preview", "")[:250],
            }
            for e in safe_entries
        ],
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "compact": summary["compact"]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
