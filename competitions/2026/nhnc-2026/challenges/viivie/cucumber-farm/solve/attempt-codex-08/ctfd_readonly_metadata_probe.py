#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ctfd-readonly-metadata-probe"
BASE = "https://nhnc.ic3dt3a.org"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,200}\}")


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


def request(path, tok=None):
    url = BASE + path
    headers = {
        "User-Agent": UA,
        "Accept": "application/json,text/html,*/*",
    }
    if tok:
        headers["Authorization"] = f"Token {tok}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    started = time.time()
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read()
            status = resp.status
            hdrs = dict(resp.headers.items())
    except urllib.error.HTTPError as e:
        raw = e.read()
        status = e.code
        hdrs = dict(e.headers.items())
    except Exception as e:
        return {"url": url, "error": repr(e), "elapsed_ms": round((time.time() - started) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    parsed = None
    if "application/json" in hdrs.get("Content-Type", ""):
        try:
            parsed = json.loads(text)
        except Exception:
            parsed = None
    return {
        "url": url,
        "status": status,
        "elapsed_ms": round((time.time() - started) * 1000, 2),
        "headers": {k: redact(v) if k.lower() in {"set-cookie", "authorization", "cookie"} else v for k, v in hdrs.items()},
        "body_len": len(raw),
        "body_sha256": hashlib.sha256(raw).hexdigest(),
        "preview": redact(text[:1200]),
        "flag_hits": [redact(x) for x in FLAG_RE.findall(text)],
        "cloudflare_markers": [m for m in ["Just a moment", "cf-mitigated", "cf_clearance", "challenge-platform"] if m.lower() in text.lower() or m.lower() in str(hdrs).lower()],
        "json": parsed,
    }


def summarize_json(obj):
    if not isinstance(obj, dict):
        return None
    data = obj.get("data")
    if isinstance(data, list):
        hits = []
        for item in data:
            if isinstance(item, dict) and ("cucumber" in json.dumps(item, ensure_ascii=False).lower() or item.get("id") == 17):
                hits.append(item)
        return hits[:3]
    if isinstance(data, dict):
        return data
    return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    paths = [
        "/api/v1/users/me",
        "/api/v1/challenges",
        "/api/v1/challenges/17",
        "/challenges",
    ]
    entries = []
    for p in paths:
        item = request(p, tok=tok)
        if tok:
            item["token_source"] = f"{source} <redacted:{len(tok)}>"
        item["json_focus"] = summarize_json(item.get("json"))
        entries.append(item)
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "entries": entries,
    }
    out = OUT / f"summary-{now_tag()}.json"
    # Avoid duplicating full parsed JSON if a request somehow succeeds with lots of board data.
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "summary": str(out.relative_to(ROOT)),
        "entries": [
            {
                "url": e.get("url"),
                "status": e.get("status"),
                "error": e.get("error"),
                "content_type": e.get("headers", {}).get("Content-Type", "") if isinstance(e.get("headers"), dict) else "",
                "body_len": e.get("body_len"),
                "cloudflare": e.get("cloudflare_markers", []),
                "flag_hits": e.get("flag_hits", []),
                "json_focus": e.get("json_focus"),
                "preview": e.get("preview", "")[:300],
                "token_source": e.get("token_source", ""),
            }
            for e in entries
        ],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
