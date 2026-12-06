#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import socket
import time
from pathlib import Path


def parse_one(buf: bytes) -> tuple[dict[str, object] | None, bytes]:
    if b"\r\n\r\n" not in buf:
        return None, buf
    head, rest = buf.split(b"\r\n\r\n", 1)
    headers: dict[str, str] = {}
    for line in head.split(b"\r\n")[1:]:
        if b":" in line:
            k, v = line.split(b":", 1)
            headers[k.decode("latin1").lower()] = v.strip().decode("latin1")
    n = int(headers.get("content-length", "0") or "0")
    if len(rest) < n:
        return None, buf
    body = rest[:n]
    remaining = rest[n:]
    status_line = head.split(b"\r\n", 1)[0].decode("latin1", "replace")
    parts = status_line.split(" ", 2)
    return {
        "status": int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0,
        "cache": headers.get("x-p1groxy-cache"),
        "content_type": headers.get("content-type"),
        "content_length": headers.get("content-length"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "body_len": len(body),
        "prefix": body[:120].decode("utf-8", "replace"),
        "has_flagish": b"R3CTF{" in body or b"r3ctf{" in body,
        "has_private_origin": b"127.0.0.1:15081" in body,
    }, remaining


def read_n(sock: socket.socket, count: int) -> list[dict[str, object]]:
    out = []
    buf = b""
    sock.settimeout(5)
    while len(out) < count:
        parsed, buf = parse_one(buf)
        if parsed is not None:
            out.append(parsed)
            continue
        try:
            chunk = sock.recv(65536)
        except TimeoutError:
            break
        if not chunk:
            break
        buf += chunk
    return out


def send_pipeline(targets: list[str]) -> list[dict[str, object]]:
    req = b""
    for i, target in enumerate(targets):
        close = "close" if i == len(targets) - 1 else "keep-alive"
        req += (
            f"GET {target} HTTP/1.1\r\n"
            "Host: localhost\r\n"
            "Accept: text/html,application/json,*/*\r\n"
            f"Connection: {close}\r\n\r\n"
        ).encode("latin1")
    with socket.create_connection(("127.0.0.1", 8080), timeout=5) as sock:
        sock.sendall(req)
        return read_n(sock, len(targets))


def send_sequential(targets: list[str]) -> list[dict[str, object]]:
    out = []
    with socket.create_connection(("127.0.0.1", 8080), timeout=5) as sock:
        sock.settimeout(5)
        for i, target in enumerate(targets):
            close = "close" if i == len(targets) - 1 else "keep-alive"
            req = (
                f"GET {target} HTTP/1.1\r\n"
                "Host: localhost\r\n"
                "Accept: text/html,application/json,*/*\r\n"
                f"Connection: {close}\r\n\r\n"
            ).encode("latin1")
            sock.sendall(req)
            got = read_n(sock, 1)
            if not got:
                out.append({"status": 0, "error": "no response before timeout"})
                break
            out.extend(got)
    return out


def single(target: str) -> dict[str, object]:
    return send_pipeline([target])[0]


def wait_ready() -> None:
    deadline = time.time() + 20
    while time.time() < deadline:
        try:
            if single("/healthz")["status"] == 200:
                return
        except Exception:
            pass
        time.sleep(0.4)
    raise SystemExit("not ready")


def main() -> None:
    wait_ready()
    # Prime public cache entries first.
    primes = {t: [single(t), single(t)] for t in ["/status", "/api/status", "/static/app.css", "/healthz"]}
    pipelines = {
        "hit_hit_mixed": send_pipeline(["/status", "/api/status", "/static/app.css", "/healthz"]),
        "miss_then_hit": send_pipeline(["/%73tatus?pipe=1", "/status", "/api/status?pipe=1", "/api/status"]),
        "hit_then_404_then_hit": send_pipeline(["/status", "/flag.txt", "/api/status"]),
        "redirect_then_hit": send_pipeline(["/static//app.css", "/static/app.css", "/status"]),
        "encoded_aliases": send_pipeline(["/%73tatus", "/api%2fstatus", "/static/./app.css", "/static/app.css"]),
    }
    sequential = {
        "hit_hit_mixed": send_sequential(["/status", "/api/status", "/static/app.css", "/healthz"]),
        "miss_then_hit": send_sequential(["/%73tatus?seq=1", "/status", "/api/status?seq=1", "/api/status"]),
        "hit_then_404_then_hit": send_sequential(["/status", "/flag.txt", "/api/status"]),
        "redirect_then_hit": send_sequential(["/static//app.css", "/static/app.css", "/status"]),
        "encoded_aliases": send_sequential(["/%73tatus", "/api%2fstatus", "/static/./app.css", "/static/app.css"]),
    }
    out = {"primes": primes, "pipelines": pipelines, "sequential": sequential, "generated_at": int(time.time())}
    Path("cache_pipeline_results.json").write_text(json.dumps(out, indent=2, sort_keys=True))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
