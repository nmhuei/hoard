#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CHAL_ROOT = ROOT.parents[1]
OUT = ROOT / "live-host-hunter"
BODY_DIR = OUT / "bodies"
BASE = "http://chal3.teagod.tech:8001/"
HOST_RE = re.compile(r"https?://([a-z0-9-]+\.chal3\.teagod\.tech(?::8001)?)", re.I)
URL_RE = re.compile(r"https?://[a-z0-9._:-]+(?:/[^\s'\"<>)]*)?", re.I)
FLAG_RE = re.compile(r"(?:NHNC|FLAG|flag)\{[^}\r\n]{1,200}\}")
SKIP_DIR_PARTS = {
    "inner-unicode-boundary-payloads",
    "payloads",
    "__pycache__",
    ".git",
}
TEXT_EXTS = {
    ".md",
    ".txt",
    ".json",
    ".jsonl",
    ".html",
    ".body",
    ".log",
    ".py",
}


def now_tag():
    return time.strftime("%Y%m%d-%H%M%S")


def safe_name(s):
    s = re.sub(r"^https?://", "", s)
    s = re.sub(r"[^A-Za-z0-9_.=-]+", "_", s).strip("_")
    return s[:180] or "root"


def redact(value):
    if value is None:
        return value
    return re.sub(r"([A-Za-z0-9_-]{20,})", lambda m: f"<redacted:{len(m.group(1))}>", str(value))


class Client:
    def __init__(self, timeout=6):
        self.timeout = timeout
        self.jar = CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def request(self, method, url, data=None, headers=None):
        headers = dict(headers or {})
        headers.setdefault("User-Agent", "codex-cucumber-live-host-hunter/08")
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
        ctype = hdrs.get("Content-Type", "")
        text = body.decode("utf-8", "replace")
        return {
            "method": method,
            "url": url,
            "status": status,
            "elapsed_ms": round((time.time() - started) * 1000, 2),
            "headers": redact_headers(hdrs),
            "cookies": redact([{"name": c.name, "value": c.value, "domain": c.domain, "path": c.path} for c in self.jar]),
            "body_len": len(body),
            "body_sha256": hashlib.sha256(body).hexdigest(),
            "body_preview": text[:1000],
            "content_type": ctype,
            "flag_hits": FLAG_RE.findall(text),
            "game_markers": marker_score(text, ctype),
            "body_raw": body,
        }


def redact_headers(hdrs):
    out = {}
    for k, v in hdrs.items():
        if k.lower() in {"set-cookie", "cookie", "authorization", "x-action-token"}:
            out[k] = redact(v)
        else:
            out[k] = v
    return out


def marker_score(text, ctype):
    markers = []
    for needle in [
        "cucumberButton",
        "Wakaba Mutsumi Farm",
        "若葉睦的小黃瓜農場",
        "actionToken",
        "flag-cucumber",
        "eventControl",
        "Mutsumi.ico",
        "CTF-Instancer",
    ]:
        if needle in text:
            markers.append(needle)
    if "application/json" in ctype and "actionToken" in text:
        markers.append("json-action-token")
    return markers


def save_body(entry, label):
    body = entry.pop("body_raw", None)
    if body is None:
        return
    BODY_DIR.mkdir(parents=True, exist_ok=True)
    path = BODY_DIR / f"{safe_name(label)}.body"
    path.write_bytes(body)
    entry["body_path"] = str(path.relative_to(ROOT))


def token_from_work():
    for p in [Path("/work/.token"), Path(".token")]:
        try:
            value = p.read_text().strip()
        except Exception:
            continue
        if 20 <= len(value) <= 300 and "\n" not in value:
            return str(p), value
    return None, None


def post_create(rounds=3):
    source, token = token_from_work()
    client = Client(timeout=8)
    entries = []
    client.request("GET", BASE)
    if not token:
        return [{"note": "no token visible; mount competition directory to retry /create"}]
    for i in range(rounds):
        data = urllib.parse.urlencode({"token": token, "captcha": ""}).encode()
        entry = client.request(
            "POST",
            urllib.parse.urljoin(BASE, "/create"),
            data=data,
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept": "application/json,text/html,*/*",
            },
        )
        entry["token_source"] = f"{source} <redacted:{len(token)}>"
        entry["body_preview"] = redact(entry.get("body_preview", ""))
        save_body(entry, f"create_round_{i}")
        entries.append(entry)
        time.sleep(2 + i)
    return entries


def mine_hosts(limit_files=2500):
    hosts = {"chal3.teagod.tech:8001"}
    urls = {BASE}
    scanned = 0
    skipped = 0
    for dirpath, dirnames, filenames in os.walk(CHAL_ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_PARTS]
        if any(part in SKIP_DIR_PARTS for part in Path(dirpath).parts):
            continue
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() not in TEXT_EXTS:
                skipped += 1
                continue
            try:
                if p.stat().st_size > 2_000_000:
                    skipped += 1
                    continue
                text = p.read_text(errors="replace")
            except Exception:
                skipped += 1
                continue
            scanned += 1
            for m in HOST_RE.finditer(text):
                host = m.group(1).lower()
                if ":" not in host:
                    host += ":8001"
                hosts.add(host)
            for m in URL_RE.finditer(text):
                u = m.group(0)
                if "chal3.teagod.tech" in u:
                    urls.add(u)
            if scanned >= limit_files:
                break
        if scanned >= limit_files:
            break
    return sorted(hosts), sorted(urls), {"scanned": scanned, "skipped": skipped}


def resolve(host):
    h = host.split(":")[0]
    try:
        return sorted(set(socket.gethostbyname_ex(h)[2]))
    except Exception as e:
        return [repr(e)]


def classify_host(host):
    client = Client(timeout=6)
    base = f"http://{host}/"
    entries = []
    for p in ["", "api/state", "game.js", ".history", "robots.txt"]:
        entry = client.request("GET", urllib.parse.urljoin(base, p), headers={"Accept": "application/json,text/html,*/*"})
        save_body(entry, f"{host}_{p or 'root'}")
        entries.append(entry)
    return {
        "host": host,
        "resolved": resolve(host),
        "entries": entries,
        "live_game": any(e.get("status") == 200 and any(m in e.get("game_markers", []) for m in ["actionToken", "json-action-token", "cucumberButton", "若葉睦的小黃瓜農場"]) for e in entries),
        "instancer": any("CTF-Instancer" in e.get("game_markers", []) for e in entries),
        "flag_hits": [hit for e in entries for hit in e.get("flag_hits", [])],
    }


def host_header_probe(hosts):
    try:
        ip = socket.gethostbyname("chal3.teagod.tech")
    except Exception:
        return []
    out = []
    for host in hosts[:20]:
        client = Client(timeout=5)
        url = f"http://{ip}:8001/"
        entry = client.request("GET", url, headers={"Host": host, "Accept": "text/html,application/json,*/*"})
        save_body(entry, f"host_header_{host}")
        out.append({
            "ip": ip,
            "host_header": host,
            "status": entry.get("status"),
            "error": entry.get("error"),
            "content_type": entry.get("content_type"),
            "body_len": entry.get("body_len"),
            "markers": entry.get("game_markers", []),
            "preview": entry.get("body_preview", "")[:300],
            "body_path": entry.get("body_path"),
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--create-rounds", type=int, default=3)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    create_entries = post_create(rounds=args.create_rounds)
    hosts, urls, mine_meta = mine_hosts()
    # Include any hostnames leaked by fresh create responses.
    for entry in create_entries:
        text = entry.get("body_preview", "")
        for m in HOST_RE.finditer(text):
            host = m.group(1).lower()
            if ":" not in host:
                host += ":8001"
            hosts.append(host)
    hosts = sorted(set(hosts))
    classifications = [classify_host(h) for h in hosts]
    host_headers = host_header_probe(hosts)
    summary = {
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "create_entries": create_entries,
        "mine_meta": mine_meta,
        "hosts": hosts,
        "urls_sample": urls[:80],
        "classifications": classifications,
        "host_header_probe": host_headers,
    }
    out = OUT / f"summary-{now_tag()}.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    compact = {
        "out": str(out.relative_to(ROOT)),
        "create_statuses": [
            {
                "status": e.get("status"),
                "error": e.get("error"),
                "preview": e.get("body_preview", "")[:180],
                "token_source": e.get("token_source", ""),
                "note": e.get("note", ""),
            }
            for e in create_entries
        ],
        "hosts": hosts,
        "classification": [
            {
                "host": c["host"],
                "resolved": c["resolved"],
                "live_game": c["live_game"],
                "instancer": c["instancer"],
                "statuses": [(urllib.parse.urlparse(e["url"]).path, e.get("status"), e.get("game_markers", []), e.get("body_len")) for e in c["entries"]],
                "flag_hits": c["flag_hits"],
            }
            for c in classifications
        ],
        "host_header": host_headers,
    }
    print(json.dumps(compact, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
