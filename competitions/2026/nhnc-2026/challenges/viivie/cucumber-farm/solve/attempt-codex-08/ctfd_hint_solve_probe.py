#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ctfd-hint-solve-probe"
BASE = "https://nhnc.ic3dt3a.org"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/149.0.0.0 Safari/537.36"
)


def token():
    for p in (Path("/work/.token"), Path(".token")):
        try:
            value = p.read_text().strip()
        except OSError:
            continue
        if value.startswith("ctfd_"):
            return str(p), value
    return None, None


def redact(obj):
    text = json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
    text = re.sub(r"NHNC\{[^}\r\n]{1,220}\}", "<redacted-flag-like>", text)
    text = re.sub(r"(ctfd_)[0-9a-f]{48,}", r"\1<redacted>", text)
    text = re.sub(r"(session=)[^;,\s]+", r"\1<redacted>", text)
    return text


def request(path, tok):
    headers = {
        "User-Agent": UA,
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": "Token " + tok if tok else "",
    }
    headers = {k: v for k, v in headers.items() if v}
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
        "preview": redact(text[:1000]),
    }


def compact_entry(entry):
    parsed = entry.get("json")
    data = parsed.get("data") if isinstance(parsed, dict) else None
    focus = None
    if isinstance(data, dict):
        focus = {}
        for key in (
            "id",
            "name",
            "category",
            "value",
            "connection_info",
            "description",
            "files",
            "hints",
            "solves",
            "solved_by_me",
            "state",
            "next_id",
            "requirements",
            "tags",
            "attribution",
        ):
            if key in data:
                focus[key] = data.get(key)
    elif isinstance(data, list):
        focus = data[:10]
    return {
        "path": entry.get("path"),
        "status": entry.get("status"),
        "error": entry.get("error"),
        "content_type": entry.get("content_type"),
        "body_len": entry.get("body_len"),
        "json_type": type(parsed).__name__ if parsed is not None else None,
        "focus": focus,
        "preview": entry.get("preview", "")[:350],
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    paths = [
        "/api/v1/challenges/17",
        "/api/v1/challenges/17/solves",
        "/api/v1/challenges/17/hints",
        "/api/v1/hints?challenge_id=17",
        "/api/v1/hints/17",
        "/api/v1/unlocks?target=17&type=hints",
        "/api/v1/submissions?challenge_id=17",
    ]
    entries = [request(path, tok) for path in paths]
    redacted_entries = json.loads(redact(entries))
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "token_source": f"{source} <redacted:{len(tok)}>" if tok else None,
        "entries": redacted_entries,
        "compact": [compact_entry(e) for e in redacted_entries],
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "compact": summary["compact"]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
