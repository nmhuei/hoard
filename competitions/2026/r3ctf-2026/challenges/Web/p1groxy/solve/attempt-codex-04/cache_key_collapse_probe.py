#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import socket
import time
from pathlib import Path


def request(port: int, target: str, headers: dict[str, str] | None = None) -> dict[str, object]:
    headers = dict(headers or {})
    headers.setdefault("Host", "localhost")
    headers.setdefault("Connection", "close")
    raw = f"GET {target} HTTP/1.1\r\n" + "".join(f"{k}: {v}\r\n" for k, v in headers.items()) + "\r\n"
    with socket.create_connection(("127.0.0.1", port), timeout=5) as s:
        s.sendall(raw.encode("latin1"))
        data = b""
        while b"\r\n\r\n" not in data:
            c = s.recv(65536)
            if not c:
                break
            data += c
        if b"\r\n\r\n" in data:
            head, rest = data.split(b"\r\n\r\n", 1)
        else:
            head, rest = data, b""
        h: dict[str, str] = {}
        for line in head.split(b"\r\n")[1:]:
            if b":" in line:
                k, v = line.split(b":", 1)
                h[k.decode("latin1").lower()] = v.strip().decode("latin1")
        n = int(h.get("content-length", "0") or "0")
        while len(rest) < n:
            c = s.recv(65536)
            if not c:
                break
            rest += c
    status_line = head.split(b"\r\n", 1)[0].decode("latin1", "replace")
    parts = status_line.split(" ", 2)
    body = rest[:n]
    text = body.decode("utf-8", "replace")
    return {
        "status": int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0,
        "reason": parts[2] if len(parts) > 2 else "",
        "cache": h.get("x-p1groxy-cache"),
        "content_type": h.get("content-type"),
        "location": h.get("location"),
        "content_length": h.get("content-length"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "body_len": len(body),
        "prefix": text[:160],
        "has_private_origin": "127.0.0.1:15081" in text,
        "has_flagish": "R3CTF{" in text or "r3ctf{" in text,
    }


def wait_ready() -> None:
    deadline = time.time() + 20
    while time.time() < deadline:
        try:
            if request(8080, "/healthz")["status"] == 200:
                return
        except OSError:
            pass
        time.sleep(0.4)
    raise SystemExit("not ready")


def main() -> None:
    wait_ready()
    targets = [
        "/status", "/status/", "/status/.", "/status/..", "/status%2f", "/status%2F",
        "/%73tatus", "/sta%74us", "/status%3bapp.css", "/status%2e", "/status%252f",
        "/api/status", "/api/status/", "/api%2fstatus", "/api%252fstatus", "/api/status%2ejson",
        "/healthz", "/healthz/", "/healthz%2f", "/robots.txt", "/robots.txt/",
        "/static/app.css", "/static//app.css", "/static/./app.css", "/static/%2e/app.css",
        "/static/app.css?x=1", "/static/app.css%3fx=1", "/static/app.css/..%2fapp.css",
        "http://foo.invalid/status", "http://foo.invalid/api/status", "http://foo.invalid/static/app.css",
    ]
    rows = []
    for target in targets:
        prox1 = request(8080, target, {"Accept": "text/html,application/json,*/*"})
        prox2 = request(8080, target, {"Accept": "text/html,application/json,*/*"})
        # Direct backend receives origin-form only; absolute-form is intentionally skipped there.
        direct = None if target.startswith("http://") else request(15081, target, {"Accept": "text/html,application/json,*/*"})
        rows.append({"target": target, "proxy_first": prox1, "proxy_second": prox2, "direct": direct})

    # Cross-prime selected normalized aliases to detect if proxy key separates what backend collapses.
    pairs = [
        ("/%73tatus", "/status"),
        ("/sta%74us", "/status"),
        ("/api%2fstatus", "/api/status"),
        ("/static//app.css", "/static/app.css"),
        ("/static/./app.css", "/static/app.css"),
        ("http://foo.invalid/api/status", "/api/status"),
    ]
    cross = []
    for a, b in pairs:
        prime = request(8080, a, {"Accept": "text/html,application/json,*/*"})
        fetch = request(8080, b, {"Accept": "text/html,application/json,*/*"})
        cross.append({"prime_target": a, "fetch_target": b, "prime": prime, "fetch": fetch})

    out = {"rows": rows, "cross": cross, "generated_at": int(time.time())}
    Path("cache_key_collapse_results.json").write_text(json.dumps(out, indent=2, sort_keys=True))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
