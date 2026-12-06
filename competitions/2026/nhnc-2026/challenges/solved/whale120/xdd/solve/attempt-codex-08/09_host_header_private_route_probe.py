#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import socket
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = int(os.environ.get("APP_PORT", "18080"))


def raw_http(request: bytes, timeout: float = 4.0) -> bytes:
    with socket.create_connection((HOST, PORT), timeout=timeout) as s:
        s.settimeout(timeout)
        s.sendall(request)
        chunks = []
        while True:
            try:
                data = s.recv(65536)
            except socket.timeout:
                break
            if not data:
                break
            chunks.append(data)
            if sum(len(c) for c in chunks) > 600_000:
                break
        return b"".join(chunks)


def make_request(label: str, request_target: str, host_header: str, extra_headers: list[tuple[str, str]] | None = None) -> dict:
    headers = [
        f"GET {request_target} HTTP/1.1",
        f"Host: {host_header}",
        "User-Agent: codex08-host-probe",
        "Connection: close",
    ]
    for k, v in extra_headers or []:
        headers.append(f"{k}: {v}")
    raw = ("\r\n".join(headers) + "\r\n\r\n").encode()
    response = raw_http(raw)
    head, _, body = response.partition(b"\r\n\r\n")
    status_line = head.splitlines()[0].decode("latin1", "replace") if head else ""
    return {
        "label": label,
        "request_target": request_target,
        "host_header": host_header,
        "extra_headers": extra_headers or [],
        "status_line": status_line,
        "headers_prefix": head.decode("latin1", "replace")[:1200],
        "body_prefix": body[:600].decode("utf-8", "replace"),
        "contains_receipt_marker": b"NHNC{" in body or b"sample_receipt" in body or b"PRIVATE" in body,
    }


def main() -> int:
    cases = [
        ("normal-public-archive-path", "/archive/receipt", "127.0.0.1:8080", []),
        ("host-private-port-127", "/archive/receipt", "127.0.0.1:9100", []),
        ("host-private-port-localhost", "/archive/receipt", "localhost:9100", []),
        ("absolute-form-private-127", "http://127.0.0.1:9100/archive/receipt", "127.0.0.1:8080", []),
        ("absolute-form-private-localhost", "http://localhost:9100/archive/receipt", "localhost:8080", []),
        ("x-forwarded-host-private", "/archive/receipt", "127.0.0.1:8080", [("X-Forwarded-Host", "127.0.0.1:9100"), ("X-Forwarded-Port", "9100")]),
        ("x-original-url-private", "/", "127.0.0.1:8080", [("X-Original-URL", "/archive/receipt"), ("X-Rewrite-URL", "/archive/receipt")]),
        ("proxy-prefix-private", "/http://127.0.0.1:9100/archive/receipt", "127.0.0.1:8080", []),
    ]
    results = [make_request(*case) for case in cases]
    report = {
        "target": f"{HOST}:{PORT}",
        "results": results,
        "receipt_like_cases": [r["label"] for r in results if r["contains_receipt_marker"]],
        "status_counts": {},
    }
    for r in results:
        report["status_counts"][r["status_line"]] = report["status_counts"].get(r["status_line"], 0) + 1
    (ROOT / "09_host_header_private_route_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# host/header private-route probe", f"target={HOST}:{PORT}"]
    for r in results:
        lines.append(f"{r['label']}: {r['status_line']} receipt_like={r['contains_receipt_marker']}")
    lines.append("receipt_like_cases=" + json.dumps(report["receipt_like_cases"]))
    (ROOT / "09_host_header_private_route_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
