#!/usr/bin/env python3
from __future__ import annotations

import gzip
import os
import socket
import subprocess
import time
import zlib
from pathlib import Path


ROOT = Path("/work")
SRC = ROOT / "solve" / "attempt-codex-02" / "src"
ATT = ROOT / "solve" / "attempt-codex-03"
BUILD = ATT / "asan-build"
PROXY = BUILD / "P1gROXY"
OUT = ATT / "request_content_asan_outputs"
LOG = ATT / "request_content_asan.log"


def raw_deflate(data: bytes) -> bytes:
    co = zlib.compressobj(6, zlib.DEFLATED, -zlib.MAX_WBITS)
    return co.compress(data) + co.flush()


def wrapped_deflate(data: bytes) -> bytes:
    return zlib.compress(data)


def make_req(method: str, target: str, body: bytes, enc: str | None, extra: list[str] | None = None) -> bytes:
    headers = [
        f"{method} {target} HTTP/1.1",
        "Host: edge.local",
        "Accept: text/html,application/json,*/*",
        "Connection: close",
        f"Content-Length: {len(body)}",
    ]
    if enc:
        headers.append(f"Content-Encoding: {enc}")
    if extra:
        headers.extend(extra)
    return ("\r\n".join(headers) + "\r\n\r\n").encode() + body


def cases() -> list[tuple[str, bytes]]:
    marker = b"REQ-CODING-MARKER-" + b"A" * 128
    huge = b"B" * (2 * 1024 * 1024)
    raw = raw_deflate(marker)
    wrapped = wrapped_deflate(marker)
    gz = gzip.compress(marker)
    huge_raw = raw_deflate(huge)
    return [
        ("post_identity", make_req("POST", "/api/status", marker, None)),
        ("post_deflate_wrapped", make_req("POST", "/api/status", wrapped, "deflate")),
        ("post_deflate_raw", make_req("POST", "/api/status", raw, "deflate")),
        ("post_deflate_raw_trunc", make_req("POST", "/api/status", raw[: max(1, len(raw)//2)], "deflate")),
        ("post_gzip", make_req("POST", "/api/status", gz, "gzip")),
        ("post_gzip_trunc", make_req("POST", "/api/status", gz[: max(1, len(gz)//2)], "gzip")),
        ("get_deflate_raw_body", make_req("GET", "/status", raw, "deflate")),
        ("get_deflate_huge", make_req("GET", "/status", huge_raw, "deflate")),
        ("post_bad_encoding_token", make_req("POST", "/api/status", marker, "deflate, gzip")),
        ("post_case_weird_gzip", make_req("POST", "/api/status", gz, "GZip")),
        ("post_double_cl_short", make_req("POST", "/api/status", raw, "deflate", [f"Content-Length: {max(0, len(raw)-2)}"])),
        ("post_double_cl_long", make_req("POST", "/api/status", raw, "deflate", [f"Content-Length: {len(raw)+8}"])),
        ("post_raw_empty", make_req("POST", "/api/status", b"", "deflate")),
        ("post_gzip_empty", make_req("POST", "/api/status", b"", "gzip")),
    ]


def start_backend() -> subprocess.Popen[bytes]:
    env = os.environ.copy()
    env.update({"PYTHONPATH": str(SRC / "services/warehousehub"), "FLASK_RUN_FROM_CLI": "false"})
    return subprocess.Popen([
        "python3", "-m", "flask", "--app", "app.app:app", "run",
        "--host", "127.0.0.1", "--port", "15081",
    ], cwd=SRC, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def start_proxy() -> subprocess.Popen[bytes]:
    env = os.environ.copy()
    env.update({
        "P1GROXY_LISTEN_HOST": "127.0.0.1",
        "P1GROXY_LISTEN_PORT": "18080",
        "P1GROXY_UPSTREAM_HOST": "127.0.0.1",
        "P1GROXY_UPSTREAM_PORT": "15081",
        "P1GROXY_SOCKET_TIMEOUT_SECONDS": "3",
        "ASAN_OPTIONS": "abort_on_error=1:detect_leaks=0:symbolize=1",
    })
    return subprocess.Popen([str(PROXY)], cwd=ATT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def send_req(payload: bytes) -> bytes:
    data = bytearray()
    with socket.create_connection(("127.0.0.1", 18080), timeout=4) as s:
        s.settimeout(4)
        s.sendall(payload)
        try:
            while True:
                chunk = s.recv(65536)
                if not chunk:
                    break
                data += chunk
        except socket.timeout:
            pass
    return bytes(data)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    lines = []
    for idx, (name, payload) in enumerate(cases()):
        backend = start_backend()
        time.sleep(1.0)
        proxy = start_proxy()
        time.sleep(0.3)
        try:
            try:
                resp = send_req(payload)
            except Exception as e:
                resp = f"CLIENT_ERROR {type(e).__name__}: {e}".encode()
            time.sleep(0.5)
            rc = proxy.poll()
            if rc is None:
                proxy.terminate()
                try:
                    proxy.wait(timeout=1)
                except subprocess.TimeoutExpired:
                    proxy.kill()
            proxy_log = proxy.stdout.read() if proxy.stdout else b""
            (OUT / f"{idx:02d}_{name}_resp.bin").write_bytes(resp)
            (OUT / f"{idx:02d}_{name}_proxy.log").write_bytes(proxy_log)
            first = resp.split(b"\r\n", 1)[0].decode("latin1", "replace")
            asan = b"ERROR: AddressSanitizer" in proxy_log or b"runtime error:" in proxy_log
            flaggy = any(x in resp for x in [b"R3CTF{", b"r3ctf{", b"FLAG", b"flag"])
            lines.append(f"{idx:02d} {name} rc={rc} first={first!r} asan={asan} flaggy={flaggy} resp_bytes={len(resp)} log_bytes={len(proxy_log)}")
        finally:
            if proxy.poll() is None:
                proxy.kill()
            backend.terminate()
            try:
                backend.wait(timeout=1)
            except subprocess.TimeoutExpired:
                backend.kill()
    LOG.write_text("\n".join(lines) + "\n")
    print(LOG.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
