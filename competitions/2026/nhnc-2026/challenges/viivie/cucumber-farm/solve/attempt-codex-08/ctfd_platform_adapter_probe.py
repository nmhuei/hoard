#!/usr/bin/env python3
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ctfd-platform-adapter-probe"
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
        if 20 <= len(value) <= 300:
            return str(p), value
    return None, None


def cf_cookie():
    value = os.environ.get("NHNC_CF_CLEARANCE") or os.environ.get("CF_CLEARANCE")
    if not value:
        raw = os.environ.get("NHNC_COOKIE") or os.environ.get("CTF_COOKIE")
        if raw and "cf_clearance=" in raw:
            return raw, "cookie-env"
        return None, None
    return "cf_clearance=" + value.strip(), "clearance-env"


def redact(text):
    if text is None:
        return text
    text = str(text)
    text = re.sub(r"NHNC\{[^}\r\n]{1,220}\}", "<redacted-flag-like>", text)
    text = re.sub(r"(cf_clearance=)[^;,\s]+", r"\1<redacted>", text)
    text = re.sub(r"(Token\s+)[A-Za-z0-9_.-]+", r"\1<redacted>", text)
    return re.sub(r"([A-Za-z0-9_-]{24,})", lambda m: f"<redacted:{len(m.group(1))}>", text)


def request(path, tok, cookie):
    url = BASE + path
    headers = {
        "User-Agent": UA,
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    if tok:
        headers["Authorization"] = "Token " + tok
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(url, headers=headers, method="GET")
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
        return {"url": url, "error": repr(e), "elapsed_ms": round((time.time() - start) * 1000, 2)}

    text = raw.decode("utf-8", "replace")
    parsed = None
    try:
        parsed = json.loads(text)
    except Exception:
        pass

    focus = None
    if isinstance(parsed, dict):
        data = parsed.get("data")
        if isinstance(data, list):
            focus = []
            for row in data:
                blob = json.dumps(row, ensure_ascii=False).lower()
                if isinstance(row, dict) and ("cucumber" in blob or "mutsumi" in blob or row.get("id") == 17):
                    focus.append({k: row.get(k) for k in ("id", "name", "category", "value", "connection_info", "solves") if k in row})
        elif isinstance(data, dict):
            focus = {k: data.get(k) for k in ("id", "name", "category", "value", "connection_info", "description", "files", "solves") if k in data}

    marker_text = (text + "\n" + json.dumps(hdrs, ensure_ascii=False)).lower()
    return {
        "url": url,
        "status": status,
        "elapsed_ms": round((time.time() - start) * 1000, 2),
        "content_type": hdrs.get("Content-Type", ""),
        "body_len": len(raw),
        "body_sha256": hashlib.sha256(raw).hexdigest(),
        "json_type": type(parsed).__name__ if parsed is not None else None,
        "focus": focus,
        "markers": [m for m in ("just a moment", "cf-mitigated", "cf_clearance", "login", "cucumber", "mutsumi") if m in marker_text],
        "headers": {k: redact(v) for k, v in hdrs.items() if k.lower() in ("content-type", "server", "set-cookie", "cf-mitigated", "location")},
        "preview": redact(text[:600]),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    cookie, cookie_source = cf_cookie()
    paths = [
        "/api/v1/users/me",
        "/api/v1/challenges",
        "/api/v1/challenges/17",
        "/challenges/17",
    ]
    entries = [request(path, tok, cookie) for path in paths]
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "request_shape": "platform-adapter-like GET with Accept+Content-Type application/json, Token auth, Chrome UA, optional cf_clearance env",
        "token_source": f"{source} <redacted:{len(tok)}>" if tok else None,
        "cookie_source": cookie_source,
        "entries": entries,
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "cookie_source": cookie_source, "entries": entries}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
