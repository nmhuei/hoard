#!/usr/bin/env python3
import hashlib
import http.client
import json
import os
import re
import socket
import time
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "proxy-fingerprint-probe" / time.strftime("%Y%m%d-%H%M%S")
FLAG_RE = re.compile(r"NHNC\{[^}\r\n]{0,200}\}")
HOST_RE = re.compile(r"([a-f0-9]{32,40}\.chal3\.teagod\.tech|chal3\.teagod\.tech)", re.I)
PATHS = ["/", "/api/state", "/.history", "/robots.txt"]


def collect_hosts():
    hosts = {"chal3.teagod.tech"}
    for rel in ["README.md", "solve/attempt-codex-06/findings.md"]:
        path = ROOT / rel
        if path.exists():
            hosts.update(h.lower() for h in HOST_RE.findall(path.read_text(encoding="utf-8", errors="ignore")))
    for path in (ROOT / "solve").glob("attempt-*/**/*"):
        if path.is_file():
            name = str(path.relative_to(ROOT))
            hosts.update(h.lower() for h in HOST_RE.findall(name))
            if path.suffix in {".md", ".txt", ".json", ".body", ".log"} and path.stat().st_size < 2_000_000:
                try:
                    hosts.update(h.lower() for h in HOST_RE.findall(path.read_text(encoding="utf-8", errors="ignore")))
                except Exception:
                    pass
    return sorted(hosts)


def resolve(host):
    try:
        return sorted({row[4][0] for row in socket.getaddrinfo(host, 8001, proto=socket.IPPROTO_TCP)})
    except Exception as exc:
        return {"error": repr(exc)}


def fetch_url(host, path, timeout=8):
    url = f"http://{host}:8001{path}"
    rec = {"url": url}
    try:
        req = Request(url, headers={"User-Agent": "attempt-codex-06-proxy-fingerprint/1.0"})
        with urlopen(req, timeout=timeout) as resp:
            body = resp.read(2000)
            text = body.decode("utf-8", "replace")
            rec.update({
                "status": resp.status,
                "headers": dict(resp.headers.items()),
                "body_sha256_2k": hashlib.sha256(body).hexdigest(),
                "body_preview": text[:500],
                "flags": FLAG_RE.findall(text),
            })
    except Exception as exc:
        rec["error"] = repr(exc)
    return rec


def fetch_ip(ip, host, path, timeout=8):
    rec = {"ip": ip, "host_header": host, "path": path}
    try:
        conn = http.client.HTTPConnection(ip, 8001, timeout=timeout)
        conn.putrequest("GET", path, skip_host=True, skip_accept_encoding=True)
        conn.putheader("Host", f"{host}:8001")
        conn.putheader("User-Agent", "attempt-codex-06-proxy-fingerprint/1.0")
        conn.endheaders()
        resp = conn.getresponse()
        body = resp.read(2000)
        text = body.decode("utf-8", "replace")
        rec.update({
            "status": resp.status,
            "reason": resp.reason,
            "headers": dict(resp.getheaders()),
            "body_sha256_2k": hashlib.sha256(body).hexdigest(),
            "body_preview": text[:500],
            "flags": FLAG_RE.findall(text),
        })
        conn.close()
    except Exception as exc:
        rec["error"] = repr(exc)
    return rec


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hosts = collect_hosts()
    dns = {host: resolve(host) for host in hosts}
    direct = []
    for host in hosts:
        for path in PATHS:
            direct.append(fetch_url(host, path))

    ips = sorted({ip for val in dns.values() if isinstance(val, list) for ip in val})
    host_header = []
    for ip in ips[:5]:
        for host in hosts[:12]:
            for path in ["/", "/api/state"]:
                host_header.append(fetch_ip(ip, host, path))

    flags = []
    live_bases = []
    for rec in direct + host_header:
        flags.extend(rec.get("flags") or [])
        if rec.get("path") == "/api/state" or str(rec.get("url", "")).endswith("/api/state"):
            body = rec.get("body_preview") or ""
            if rec.get("status") == 200 and "actionToken" in body and "state" in body:
                base = rec.get("url") or f"http://{rec.get('host_header')}:8001"
                live_bases.append(base)

    summary = {
        "hosts": hosts,
        "dns": dns,
        "direct": direct,
        "host_header": host_header,
        "flags": sorted(set(flags)),
        "live_bases": live_bases,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "summary": str(OUT / "summary.json"),
        "host_count": len(hosts),
        "ip_count": len(ips),
        "live_bases": live_bases,
        "flag_count": len(summary["flags"]),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
