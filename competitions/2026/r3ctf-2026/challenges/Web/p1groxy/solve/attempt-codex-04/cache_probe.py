#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import socket
import time
from dataclasses import dataclass
from pathlib import Path


HOST = "127.0.0.1"
PORT = 8080


@dataclass
class Resp:
    status: int
    reason: str
    headers: dict[str, str]
    body: bytes
    raw_head: bytes


def recv_response(sock: socket.socket) -> bytes:
    sock.settimeout(5)
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = sock.recv(65536)
        if not chunk:
            return data
        data += chunk
    head, rest = data.split(b"\r\n\r\n", 1)
    headers: dict[str, str] = {}
    for line in head.split(b"\r\n")[1:]:
        if b":" in line:
            k, v = line.split(b":", 1)
            headers[k.decode("latin1").lower()] = v.strip().decode("latin1")
    n = int(headers.get("content-length", "0") or "0")
    while len(rest) < n:
        chunk = sock.recv(65536)
        if not chunk:
            break
        rest += chunk
    return head + b"\r\n\r\n" + rest[:n]


def parse_response(raw: bytes) -> Resp:
    head, body = raw.split(b"\r\n\r\n", 1)
    status_line = head.split(b"\r\n", 1)[0].decode("latin1", "replace")
    parts = status_line.split(" ", 2)
    status = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
    reason = parts[2] if len(parts) > 2 else ""
    headers: dict[str, str] = {}
    for line in head.split(b"\r\n")[1:]:
        if b":" in line:
            k, v = line.split(b":", 1)
            headers[k.decode("latin1").lower()] = v.strip().decode("latin1")
    return Resp(status, reason, headers, body, head)


def raw_request(target: str, headers: dict[str, str] | None = None, method: str = "GET") -> Resp:
    headers = dict(headers or {})
    headers.setdefault("Host", "localhost")
    headers.setdefault("Connection", "close")
    req = f"{method} {target} HTTP/1.1\r\n"
    for k, v in headers.items():
        req += f"{k}: {v}\r\n"
    req += "\r\n"
    with socket.create_connection((HOST, PORT), timeout=5) as sock:
        sock.sendall(req.encode("latin1"))
        return parse_response(recv_response(sock))


def summarize(resp: Resp) -> dict[str, object]:
    body = resp.body
    text = body[:200].decode("utf-8", "replace")
    return {
        "status": resp.status,
        "reason": resp.reason,
        "cache": resp.headers.get("x-p1groxy-cache"),
        "content_type": resp.headers.get("content-type"),
        "content_encoding": resp.headers.get("content-encoding"),
        "cache_control": resp.headers.get("cache-control"),
        "vary": resp.headers.get("vary"),
        "content_length": resp.headers.get("content-length"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "body_len": len(body),
        "prefix": text,
        "has_private_origin": "127.0.0.1:15081" in body.decode("utf-8", "replace"),
        "has_flagish": ("R3CTF{" in body.decode("utf-8", "replace") or "r3ctf{" in body.decode("utf-8", "replace")),
    }


def wait_ready() -> None:
    deadline = time.time() + 20
    last = None
    while time.time() < deadline:
        try:
            r = raw_request("/healthz")
            if r.status == 200:
                return
            last = r.status
        except Exception as exc:
            last = repr(exc)
        time.sleep(0.4)
    raise SystemExit(f"service not ready: {last}")


def pair(name: str, prime_target: str, fetch_target: str, prime_headers: dict[str, str] | None = None, fetch_headers: dict[str, str] | None = None) -> dict[str, object]:
    prime = raw_request(prime_target, prime_headers)
    fetch = raw_request(fetch_target, fetch_headers)
    repeat = raw_request(fetch_target, fetch_headers)
    return {
        "name": name,
        "prime_target": prime_target,
        "fetch_target": fetch_target,
        "prime": summarize(prime),
        "fetch": summarize(fetch),
        "repeat": summarize(repeat),
        "fetch_equals_prime": fetch.body == prime.body,
        "repeat_equals_fetch": repeat.body == fetch.body,
    }


def main() -> None:
    wait_ready()
    tests: list[dict[str, object]] = []

    for target in ["/", "/status", "/api/status", "/healthz", "/robots.txt", "/static/app.css"]:
        first = raw_request(target, {"Accept": "text/html,application/json,*/*"})
        second = raw_request(target, {"Accept": "text/html,application/json,*/*"})
        tests.append({
            "name": f"baseline-cache-{target}",
            "target": target,
            "first": summarize(first),
            "second": summarize(second),
            "second_hit_same_body": second.headers.get("x-p1groxy-cache") == "hit" and first.body == second.body,
        })

    tests.extend([
        pair("absolute-form-collapses-to-origin-key", "http://example.invalid/status", "/status", {"Accept": "text/html"}, {"Accept": "text/html"}),
        pair("host-unkeyed-no-poison", "/status", "/status", {"Host": "evil.example", "Accept": "text/html"}, {"Host": "localhost", "Accept": "text/html"}),
        pair("accept-key-separates", "/status", "/status", {"Accept": "text/html"}, {"Accept": "application/json"}),
        pair("query-kept-separate", "/status?codex=1", "/status", {"Accept": "text/html"}, {"Accept": "text/html"}),
        pair("static-suffix-deception", "/status/app.css", "/status/app.css", {"Accept": "text/html"}, {"Accept": "text/html"}),
        pair("semicolon-deception", "/status;app.css", "/status;app.css", {"Accept": "text/html"}, {"Accept": "text/html"}),
        pair("percent-nul-css-deception", "/status%00.css", "/status%00.css", {"Accept": "text/html"}, {"Accept": "text/html"}),
        pair("accept-encoding-unkeyed-deflate-to-identity", "/", "/", {"Accept": "text/html", "Accept-Encoding": "deflate"}, {"Accept": "text/html", "Accept-Encoding": "identity"}),
        pair("accept-encoding-unkeyed-identity-to-deflate", "/", "/", {"Accept": "application/xhtml+xml", "Accept-Encoding": "identity"}, {"Accept": "application/xhtml+xml", "Accept-Encoding": "deflate"}),
    ])

    out = {
        "generated_at": int(time.time()),
        "tests": tests,
    }
    Path("cache_probe_results.json").write_text(json.dumps(out, indent=2, sort_keys=True))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
