#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ctfd-api-header-matrix"
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
PATHS = ["/api/v1/users/me", "/api/v1/users/me/", "/api/v1/challenges/17", "/api/v1/challenges/17/"]


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def token():
    for p in [Path("/work/.token"), Path(".token")]:
        try:
            v = p.read_text().strip()
        except Exception:
            continue
        if 20 <= len(v) <= 300:
            return str(p), v
    return None, None


def redact(s):
    if s is None:
        return s
    s = re.sub(r"NHNC\{[^}\r\n]{1,200}\}", "<redacted-flag-like>", str(s))
    return re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))}>", s)


def req(path, headers):
    url = BASE + path
    h = {"User-Agent": UA, **headers}
    request = urllib.request.Request(url, headers=h, method="GET")
    started = time.time()
    try:
        with urllib.request.urlopen(request, timeout=12) as resp:
            raw = resp.read()
            status = resp.status
            rh = dict(resp.headers.items())
    except urllib.error.HTTPError as e:
        raw = e.read()
        status = e.code
        rh = dict(e.headers.items())
    except Exception as e:
        return {"url": url, "error": repr(e), "elapsed_ms": round((time.time() - started) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    parsed = None
    try:
        parsed = json.loads(text)
    except Exception:
        pass
    focus = None
    if isinstance(parsed, dict):
        data = parsed.get("data")
        if isinstance(data, dict):
            focus = {k: data.get(k) for k in ["id", "name", "category", "value", "connection_info", "solves", "solved_by_me", "hints", "files", "solution_id", "solution_state"] if k in data}
    return {
        "url": url,
        "status": status,
        "elapsed_ms": round((time.time() - started) * 1000, 2),
        "content_type": rh.get("Content-Type", ""),
        "body_len": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "json_type": type(parsed).__name__ if parsed is not None else None,
        "json_focus": focus,
        "preview": redact(text[:300]),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    header_sets = [
        ("json-token", {"Accept": "application/json", "Authorization": f"Token {tok}"} if tok else {"Accept": "application/json"}),
        ("json-token-xhr", {"Accept": "application/json", "X-Requested-With": "XMLHttpRequest", "Authorization": f"Token {tok}"} if tok else {"Accept": "application/json", "X-Requested-With": "XMLHttpRequest"}),
        ("json-bearer", {"Accept": "application/json", "Authorization": f"Bearer {tok}"} if tok else {"Accept": "application/json"}),
        ("json-noauth", {"Accept": "application/json"}),
    ]
    entries = []
    for label, headers in header_sets:
        safe_headers = {k: ("<redacted-token>" if k.lower() == "authorization" else v) for k, v in headers.items()}
        for path in PATHS:
            item = req(path, headers)
            item["label"] = label
            item["request_headers"] = safe_headers
            if tok and "Authorization" in headers:
                item["token_source"] = f"{source} <redacted:{len(tok)}>"
            entries.append(item)
    summary = {"started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "entries": entries}
    out = OUT / f"summary-{now_tag()}.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "entries": entries}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
