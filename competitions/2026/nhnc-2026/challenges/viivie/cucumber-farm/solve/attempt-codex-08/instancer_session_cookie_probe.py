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
OUT = ROOT / "instancer-session-cookie-probe"
BASE = "http://chal3.teagod.tech:8001"
UA = "codex-cucumber-instancer-session-cookie/08"
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{1,220}\}")


def token():
    for p in (Path("/work/.token"), Path(".token")):
        try:
            value = p.read_text().strip()
        except OSError:
            continue
        if value.startswith("ctfd_") and len(value) >= 60:
            return str(p), value
    return None, None


def redact(text):
    if text is None:
        return text
    text = str(text)
    text = FLAG_RE.sub("<redacted-flag-like>", text)
    text = re.sub(r"(ctfd_)[0-9a-f]{48,}", r"\1<redacted>", text)
    return re.sub(r"([A-Za-z0-9_.=-]{32,})", lambda m: f"<redacted:{len(m.group(1))}>", text)


def request(method, path, body=None, headers=None):
    headers = {"User-Agent": UA, **(headers or {})}
    data = body
    if isinstance(body, str):
        data = body.encode()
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
        return {"method": method, "path": path, "error": repr(e), "elapsed_ms": round((time.time() - start) * 1000, 2)}
    text = raw.decode("utf-8", "replace")
    return {
        "method": method,
        "path": path,
        "status": status,
        "elapsed_ms": round((time.time() - start) * 1000, 2),
        "headers": {k: redact(v) for k, v in hdrs.items() if k.lower() in ("content-type", "server", "set-cookie", "location")},
        "body_len": len(raw),
        "body_sha256": hashlib.sha256(raw).hexdigest(),
        "flags": [redact(x) for x in FLAG_RE.findall(text)],
        "markers": [m for m in ("CTF-Instancer", "Internal server error", "Invalid Token", "Captcha", "InstanceId", "ExpiredAt", "chal3", "NHNC{") if m.lower() in text.lower()],
        "preview": redact(text[:700]),
    }


def source_fact():
    cfg = ROOT / "instancer-id-source-probe/20260706-072427/raw/utils/config/config.go"
    main = ROOT / "instancer-id-source-probe/20260706-072427/raw/main.go"
    facts = {}
    for name, path in (("config", cfg), ("main", main)):
        try:
            text = path.read_text()
        except OSError:
            text = ""
        facts[name] = {
            "has_crypto_rand_secret": "crypto/rand" in text and "rand.Read(Secret)" in text,
            "has_cookie_store": "cookie.NewStore(config.Secret)" in text,
            "has_session_env_name": "Sessionname = os.Getenv(\"SESSIONNAME\")" in text,
        }
    return facts


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    rows = []

    rows.append(request("GET", "/"))
    rows.append(request("POST", "/destroy", body=b"", headers={"Content-Type": "application/x-www-form-urlencoded"}))

    if tok:
        body = urllib.parse.urlencode({"token": tok}).encode()
        rows.append(request("POST", "/create", body=body, headers={"Content-Type": "application/x-www-form-urlencoded"}))

    candidate_values = [
        "name=21",
        "name=gunsmith",
        "session=21",
        "session=gunsmith",
        "gin-session=21",
        "ctf-instancer-session=21",
        "ctfd_session=21",
        'session={"name":"21"}',
        "session=eyJuYW1lIjoiMjEifQ==",
    ]
    for cookie in candidate_values:
        rows.append(request("GET", "/", headers={"Cookie": cookie}))

    interesting = [
        {
            "method": r.get("method"),
            "path": r.get("path"),
            "status": r.get("status"),
            "set_cookie": r.get("headers", {}).get("Set-Cookie"),
            "location": r.get("headers", {}).get("Location"),
            "markers": r.get("markers"),
            "body_len": r.get("body_len"),
            "error": r.get("error"),
        }
        for r in rows
        if r.get("headers", {}).get("Set-Cookie") or r.get("status", 0) >= 500 or "InstanceId" in (r.get("markers") or []) or r.get("flags")
    ]
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "source_facts": source_fact(),
        "token_source": f"{source} <redacted:{len(tok)}>" if tok else None,
        "rows": rows,
        "interesting": interesting,
        "conclusion": [
            "Public CTF-Instancer source generates the Gin cookie signing key with crypto/rand at startup.",
            "Live root/destroy/create responses are checked for Set-Cookie/debug/accesspoint behavior and raw cookie acceptance.",
        ],
    }
    out = OUT / ("summary-" + time.strftime("%Y%m%d-%H%M%S") + ".json")
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps({"summary": str(out.relative_to(ROOT)), "source_facts": summary["source_facts"], "interesting": interesting}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
