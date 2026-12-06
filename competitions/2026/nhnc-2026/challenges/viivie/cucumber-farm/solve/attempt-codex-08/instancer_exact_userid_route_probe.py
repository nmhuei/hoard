#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "instancer-exact-userid-route-probe"
BASE = "http://chal3.teagod.tech:8001"
UA = "codex-cucumber-instancer-exact-userid/08"
USER_ID = "21"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,220}\}")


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
    text = FLAG_RE.sub("<redacted-flag-like>", text)
    text = re.sub(r"(ctfd_)[0-9a-f]{48,}", r"\1<redacted>", text)
    return re.sub(r"([A-Za-z0-9_.=-]{32,})", lambda m: f"<redacted:{len(m.group(1))}>", text)


def request(label, method, path, body=None, headers=None):
    headers = {"User-Agent": UA, "Accept": "application/json,text/html,*/*", **(headers or {})}
    data = body
    if isinstance(data, str):
        data = data.encode()
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    start = time.time()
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
        return {"label": label, "method": method, "path": path, "error": repr(e), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    parsed = None
    try:
        parsed = json.loads(text)
    except Exception:
        pass
    return {
        "label": label,
        "method": method,
        "path": path,
        "status": status,
        "elapsed_ms": round((time.time() - start) * 1000, 2),
        "content_type": hdrs.get("Content-Type", ""),
        "headers": {k: redact(v) for k, v in hdrs.items() if k.lower() in ("content-type", "server", "set-cookie", "location")},
        "body_len": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "json": parsed if isinstance(parsed, dict) and len(text) < 2000 else None,
        "flags": [redact(x) for x in FLAG_RE.findall(text)],
        "markers": [m for m in ("CTF-Instancer", "Internal server error", "Invalid Token", "Captcha", "expiredat", "accesspoint", "flag") if m.lower() in text.lower()],
        "preview": redact(text[:700]),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    auth_headers = {"Authorization": "Token " + tok} if tok else {}
    json_body = json.dumps({"userid": int(USER_ID)}).encode()
    rows = []
    for path in (
        "/",
        "/?userid=" + USER_ID,
        "/flag",
        "/flag?userid=" + USER_ID,
        "/api/flag?userid=" + USER_ID,
        "/create?userid=" + USER_ID,
    ):
        rows.append(request("get-noauth-" + path, "GET", path))
        rows.append(request("get-ctfd-auth-" + path, "GET", path, headers=auth_headers))
    rows.append(request("post-json-create-noauth", "POST", "/create", body=json_body, headers={"Content-Type": "application/json"}))
    rows.append(request("post-json-create-ctfd-auth", "POST", "/create", body=json_body, headers={"Content-Type": "application/json", **auth_headers}))
    if tok:
        form = urllib.parse.urlencode({"token": tok}).encode()
        rows.append(request("post-web-form-create-control", "POST", "/create", body=form, headers={"Content-Type": "application/x-www-form-urlencoded"}))
    interesting = [
        {
            "label": r.get("label"),
            "status": r.get("status"),
            "error": r.get("error"),
            "markers": r.get("markers"),
            "headers": r.get("headers"),
            "json": r.get("json"),
            "preview": r.get("preview", "")[:180],
        }
        for r in rows
        if r.get("status") not in (200, 404) or r.get("json") or r.get("flags") or "accesspoint" in (r.get("markers") or [])
    ]
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "source_assumption": "models/auth/ctfd.go returns CTFd user id as string; current /api/v1/users/me id is 21",
        "token_source": f"{source} <redacted:{len(tok)}>" if tok else None,
        "rows": rows,
        "interesting": interesting,
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "interesting": interesting}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
