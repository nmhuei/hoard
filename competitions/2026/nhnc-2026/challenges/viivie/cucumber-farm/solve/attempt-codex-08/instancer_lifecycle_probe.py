#!/usr/bin/env python3
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "instancer-lifecycle-probe"
BODY_DIR = OUT / "bodies"
BASE = "http://chal3.teagod.tech:8001/"
FLAG_RE = re.compile(r"(?:NHNC|FLAG|flag)\{[^}\r\n]{1,200}\}")
URL_RE = re.compile(r"https?://[a-z0-9._:-]*chal3\.teagod\.tech(?::8001)?[^\s'\"<>)]*", re.I)


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def safe_name(s):
    s = re.sub(r"[^A-Za-z0-9_.=-]+", "_", s).strip("_")
    return s[:180] or "body"


def redact(value):
    if value is None:
        return value
    return re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))}>", str(value))


def token():
    for path in [Path("/work/.token"), Path(".token")]:
        try:
            value = path.read_text().strip()
        except Exception:
            continue
        if 20 <= len(value) <= 300 and "\n" not in value:
            return str(path), value
    return None, None


class Client:
    def __init__(self):
        self.jar = CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def request(self, method, path, body=None, headers=None, timeout=8):
        url = urllib.parse.urljoin(BASE, path)
        headers = dict(headers or {})
        headers.setdefault("User-Agent", "codex-cucumber-instancer-lifecycle/08")
        if isinstance(body, str):
            body = body.encode()
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        started = time.time()
        try:
            resp = self.opener.open(req, timeout=timeout)
            raw = resp.read()
            status = resp.status
            hdrs = dict(resp.headers.items())
        except urllib.error.HTTPError as e:
            raw = e.read()
            status = e.code
            hdrs = dict(e.headers.items())
        except Exception as e:
            return {"method": method, "url": url, "error": repr(e), "elapsed_ms": round((time.time() - started) * 1000, 2)}
        text = raw.decode("utf-8", "replace")
        entry = {
            "method": method,
            "url": url,
            "status": status,
            "elapsed_ms": round((time.time() - started) * 1000, 2),
            "headers": {k: redact(v) if k.lower() in {"set-cookie", "cookie", "authorization"} else v for k, v in hdrs.items()},
            "cookies": redact([{"name": c.name, "value": c.value, "domain": c.domain, "path": c.path} for c in self.jar]),
            "body_len": len(raw),
            "body_sha256": hashlib.sha256(raw).hexdigest(),
            "body_preview": redact(text[:1200]),
            "flag_hits": FLAG_RE.findall(text),
            "chal3_urls": [redact(u) for u in URL_RE.findall(text)],
            "body_raw": raw,
        }
        save_body(entry, f"{method}_{safe_name(path)}_{status}")
        return entry


def save_body(entry, label):
    raw = entry.pop("body_raw", None)
    if raw is None:
        return
    BODY_DIR.mkdir(parents=True, exist_ok=True)
    path = BODY_DIR / f"{safe_name(label)}.body"
    path.write_bytes(raw)
    entry["body_path"] = str(path.relative_to(ROOT))


def post_form(client, path, fields, label):
    data = urllib.parse.urlencode(fields).encode()
    entry = client.request(
        "POST",
        path,
        body=data,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json,text/html,*/*",
        },
    )
    entry["label"] = label
    return entry


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    source, tok = token()
    client = Client()
    entries = []
    entries.append(client.request("GET", "/"))
    if not tok:
        entries.append({"note": "no token visible; mount competition directory"})
    else:
        token_note = f"{source} <redacted:{len(tok)}>"
        variants = [
            ("destroy-empty", "/destroy", {"token": tok, "captcha": ""}),
            ("destroy-token-only", "/destroy", {"token": tok}),
            ("create-canonical", "/create", {"token": tok, "captcha": ""}),
            ("create-g-recaptcha-empty", "/create", {"token": tok, "captcha": "", "g-recaptcha-response": ""}),
            ("create-captcha-response-empty", "/create", {"token": tok, "captcha_response": ""}),
        ]
        for label, path, fields in variants:
            entry = post_form(client, path, fields, label)
            entry["token_source"] = token_note
            entries.append(entry)
            time.sleep(2)
            # If a create appears to return access info, immediately classify it and stop.
            if label.startswith("create") and (entry.get("chal3_urls") or "Your instance" in entry.get("body_preview", "")):
                break
        entries.append(client.request("GET", "/"))
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "entries": entries,
    }
    out = OUT / f"summary-{now_tag()}.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "out": str(out.relative_to(ROOT)),
        "entries": [
            {
                "label": e.get("label", ""),
                "method": e.get("method"),
                "url": e.get("url"),
                "status": e.get("status"),
                "error": e.get("error"),
                "body_len": e.get("body_len"),
                "content_type": e.get("headers", {}).get("Content-Type", "") if isinstance(e.get("headers"), dict) else "",
                "preview": e.get("body_preview", "")[:260],
                "chal3_urls": e.get("chal3_urls", []),
                "flag_hits": e.get("flag_hits", []),
                "token_source": e.get("token_source", ""),
                "note": e.get("note", ""),
            }
            for e in entries
        ],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
