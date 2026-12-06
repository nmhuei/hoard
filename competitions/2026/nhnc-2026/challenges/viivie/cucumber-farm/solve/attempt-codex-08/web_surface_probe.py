#!/usr/bin/env python3
import argparse
import base64
import hashlib
import html
import json
import os
import re
import socket
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "web-surface-probe"
BODY_DIR = OUT / "bodies"
BASE = "http://chal3.teagod.tech:8001/"
FLAG_RE = re.compile(r"(?:NHNC|FLAG|flag)\{[^}\r\n]{1,200}\}")


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def safe_name(s):
    s = re.sub(r"^https?://", "", s)
    s = re.sub(r"[^A-Za-z0-9_.=-]+", "_", s).strip("_")
    return s[:180] or "root"


def redact(value):
    if value is None:
        return value
    text = str(value)
    text = re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))}>", text)
    return text


class Client:
    def __init__(self, timeout=8):
        self.timeout = timeout
        self.jar = CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def request(self, method, url, data=None, headers=None):
        headers = dict(headers or {})
        headers.setdefault("User-Agent", "codex-cucumber-web-probe/08")
        if data is not None and isinstance(data, str):
            data = data.encode()
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        started = time.time()
        try:
            resp = self.opener.open(req, timeout=self.timeout)
            body = resp.read()
            status = resp.status
            hdrs = dict(resp.headers.items())
        except urllib.error.HTTPError as e:
            body = e.read()
            status = e.code
            hdrs = dict(e.headers.items())
        except Exception as e:
            return {
                "method": method,
                "url": url,
                "error": repr(e),
                "elapsed_ms": round((time.time() - started) * 1000, 2),
            }
        elapsed_ms = round((time.time() - started) * 1000, 2)
        decoded = decode_preview(body, hdrs.get("Content-Type", ""))
        return {
            "method": method,
            "url": url,
            "status": status,
            "elapsed_ms": elapsed_ms,
            "headers": redact_headers(hdrs),
            "cookies": [redact_cookie(c) for c in self.jar],
            "body_len": len(body),
            "body_sha256": hashlib.sha256(body).hexdigest(),
            "body_preview": decoded[:1000],
            "body_raw": body,
            "flag_hits": FLAG_RE.findall(decoded),
        }


def decode_preview(body, ctype):
    charset = "utf-8"
    m = re.search(r"charset=([^;\s]+)", ctype or "", re.I)
    if m:
        charset = m.group(1).strip('"')
    try:
        return body.decode(charset, "replace")
    except LookupError:
        return body.decode("utf-8", "replace")


def redact_headers(hdrs):
    out = {}
    for k, v in hdrs.items():
        if k.lower() in {"set-cookie", "cookie", "authorization", "x-action-token"}:
            out[k] = redact(v)
        else:
            out[k] = v
    return out


def redact_cookie(c):
    return {
        "name": c.name,
        "value": redact(c.value),
        "domain": c.domain,
        "path": c.path,
        "secure": c.secure,
        "expires": c.expires,
    }


def save_body(entry, label):
    body = entry.pop("body_raw", None)
    if body is None:
        return
    BODY_DIR.mkdir(parents=True, exist_ok=True)
    path = BODY_DIR / f"{safe_name(label)}.body"
    path.write_bytes(body)
    entry["body_path"] = str(path.relative_to(ROOT))


def extract_urls(text, base):
    urls = set()
    for pat in [
        r"""(?:href|src|action)\s*=\s*["']([^"']+)["']""",
        r"""fetch\(\s*["']([^"']+)["']""",
        r"""api\(\s*["'][A-Z]+["']\s*,\s*["']([^"']+)["']""",
    ]:
        for m in re.finditer(pat, text):
            urls.add(urllib.parse.urljoin(base, html.unescape(m.group(1))))
    return sorted(urls)


def token_candidates(stdin_token=None):
    if stdin_token:
        value = stdin_token.strip()
        if 20 <= len(value) <= 300 and "\n" not in value:
            yield "stdin", value
    paths = [
        Path(".token"),
        Path(".ctfd_token"),
        Path(".nhnc_token"),
        Path("token"),
        Path("../../.token"),
        Path("../../token"),
        Path("../../ctfd.token"),
        Path("../../.ctfd_token"),
        Path("../../.nhnc_token"),
        Path("/work/.token"),
        Path("/work/.ctfd_token"),
        Path("/work/.nhnc_token"),
        Path("/work/../../.token"),
        Path("/work/../../.ctfd_token"),
        Path("/work/../../.nhnc_token"),
    ]
    seen = set()
    for p in paths:
        try:
            rp = p.resolve()
        except Exception:
            continue
        if rp in seen:
            continue
        seen.add(rp)
        try:
            value = rp.read_text().strip()
        except Exception:
            continue
        if 20 <= len(value) <= 300 and "\n" not in value:
            yield str(rp), value


def try_create(client, base, stdin_token=None):
    results = []
    form = client.request("GET", base)
    save_body(form, "create_root")
    results.append(form)
    tokens = list(token_candidates(stdin_token))
    for idx, (path, token) in enumerate(tokens[:3]):
        data = urllib.parse.urlencode({"token": token, "captcha": ""}).encode()
        entry = client.request(
            "POST",
            urllib.parse.urljoin(base, "/create"),
            data=data,
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept": "application/json,text/html,*/*",
            },
        )
        entry["token_source"] = f"{path} <redacted:{len(token)}>"
        entry["body_preview"] = redact(entry.get("body_preview", ""))
        save_body(entry, f"create_post_{idx}")
        results.append(entry)
        time.sleep(1.0)
    if not tokens:
        results.append({"note": "no local token candidate found for /create replay"})
    return results


def raw_options(host, port, target):
    try:
        with socket.create_connection((host, port), timeout=6) as sock:
            req = f"OPTIONS {target} HTTP/1.1\r\nHost: {host}:{port}\r\nUser-Agent: codex-cucumber-web-probe/08\r\nAccept: */*\r\nConnection: close\r\n\r\n"
            sock.sendall(req.encode())
            chunks = []
            while True:
                b = sock.recv(4096)
                if not b:
                    break
                chunks.append(b)
        raw = b"".join(chunks)
        return raw.decode("utf-8", "replace")[:2000]
    except Exception as e:
        return repr(e)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=BASE)
    ap.add_argument("--token-stdin", action="store_true")
    args = ap.parse_args()
    stdin_token = None
    if args.token_stdin:
        try:
            stdin_token = os.read(0, 4096).decode("utf-8", "replace").strip()
        except Exception:
            stdin_token = None
    base = args.base.rstrip("/") + "/"
    OUT.mkdir(parents=True, exist_ok=True)
    client = Client()
    paths = [
        "",
        "robots.txt",
        ".history",
        "game.js",
        "styles.css",
        "Mutsumi.ico",
        "api/state",
        "api/save",
        "api/load",
        "api/click",
        "api/buy-upgrade",
        "api/buy-badge",
        "api/buy-consumable",
        "api/trigger-event",
        "api/redeem-code",
        "api/reset",
        "create",
        "static/",
        "game/",
        "data/",
    ]
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "base": base,
        "requests": [],
        "derived_urls": [],
        "create_attempts": [],
        "raw_options": {},
    }
    for p in paths:
        method = "GET"
        url = urllib.parse.urljoin(base, p)
        entry = client.request(method, url, headers={"Accept": "text/html,application/json,*/*"})
        save_body(entry, p or "root")
        summary["requests"].append(entry)
        if entry.get("status") and "text" in (entry.get("headers", {}).get("Content-Type", "")):
            summary["derived_urls"].extend(extract_urls(entry.get("body_preview", ""), url))
    parsed = urllib.parse.urlparse(base)
    if parsed.scheme == "http":
        for target in ["/", "/api/state", "/api/load", "/create"]:
            summary["raw_options"][target] = raw_options(parsed.hostname, parsed.port or 80, target)
    summary["derived_urls"] = sorted(set(summary["derived_urls"]))
    summary["create_attempts"] = try_create(client, base, stdin_token=stdin_token)
    out = OUT / f"summary-{now_tag()}.json"
    sanitized = json.loads(json.dumps(summary, default=str))
    out.write_text(json.dumps(sanitized, indent=2, ensure_ascii=False))
    compact = {
        "out": str(out.relative_to(ROOT)),
        "base": base,
        "statuses": [
            {
                "path": urllib.parse.urlparse(r["url"]).path,
                "status": r.get("status"),
                "error": r.get("error"),
                "server": r.get("headers", {}).get("Server"),
                "content_type": r.get("headers", {}).get("Content-Type"),
                "body_len": r.get("body_len"),
                "flag_hits": r.get("flag_hits"),
            }
            for r in summary["requests"]
        ],
        "create": [
            {
                "status": r.get("status"),
                "error": r.get("error"),
                "server": r.get("headers", {}).get("Server", "") if isinstance(r, dict) else "",
                "content_type": r.get("headers", {}).get("Content-Type", "") if isinstance(r, dict) else "",
                "preview": r.get("body_preview", "")[:300] if isinstance(r, dict) else "",
                "token_source": r.get("token_source", "") if isinstance(r, dict) else "",
                "note": r.get("note", "") if isinstance(r, dict) else "",
            }
            for r in summary["create_attempts"]
        ],
        "derived_urls": summary["derived_urls"][:20],
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
