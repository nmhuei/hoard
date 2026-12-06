#!/usr/bin/env python3
from __future__ import annotations

import gzip
import os
import socket
import subprocess
import threading
import time
import zlib
from pathlib import Path


ROOT = Path("/work")
SRC = ROOT / "solve" / "attempt-codex-02" / "src"
ATT = ROOT / "solve" / "attempt-codex-03"
BUILD = ATT / "asan-build"
OUT = ATT / "upstream_asan_outputs"
LOG = ATT / "upstream_response_asan.log"
PROXY = BUILD / "P1gROXY"


def http_response(headers: list[tuple[str, str]], body: bytes, status: bytes = b"HTTP/1.1 200 OK") -> bytes:
    out = bytearray(status + b"\r\n")
    for k, v in headers:
        out += f"{k}: {v}\r\n".encode()
    out += b"\r\n" + body
    return bytes(out)


def chunked(chunks: list[bytes], trailers: bytes = b"") -> bytes:
    out = bytearray()
    for c in chunks:
        out += f"{len(c):x}\r\n".encode() + c + b"\r\n"
    out += b"0\r\n" + trailers + b"\r\n"
    return bytes(out)


def raw_deflate(data: bytes) -> bytes:
    co = zlib.compressobj(6, zlib.DEFLATED, -zlib.MAX_WBITS)
    return co.compress(data) + co.flush()


def wrapped_deflate(data: bytes) -> bytes:
    return zlib.compress(data)


def cases() -> list[tuple[str, bytes]]:
    html_private = b'<html><a href="http://127.0.0.1:15081/status">x</a></html>'
    large = b"A" * 70000
    raw = raw_deflate(html_private)
    wrapped = wrapped_deflate(html_private)
    gz = gzip.compress(html_private)
    return [
        ("baseline_private_html", http_response([("Content-Type", "text/html"), ("Content-Length", str(len(html_private)))], html_private)),
        ("duplicate_cl_short_last", b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: 999\r\nContent-Length: 5\r\n\r\nHELLOTRAIL"),
        ("duplicate_cl_long_last", b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: 5\r\nContent-Length: 999\r\n\r\nHELLO"),
        ("chunk_ext_private", http_response([("Content-Type", "text/html"), ("Transfer-Encoding", "chunked")], chunked([html_private[:10], html_private[10:]], b"X-T: y\r\n"))),
        ("chunk_bad_delim", b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nTransfer-Encoding: chunked\r\n\r\n5\r\nHELLOxx0\r\n\r\n"),
        ("chunk_huge_size", b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nTransfer-Encoding: chunked\r\n\r\nffffffffffffffff\r\nA\r\n0\r\n\r\n"),
        ("deflate_wrapped_private", http_response([("Content-Type", "text/html"), ("Content-Encoding", "deflate"), ("Content-Length", str(len(wrapped)))], wrapped)),
        ("deflate_raw_private", http_response([("Content-Type", "text/html"), ("Content-Encoding", "deflate"), ("Content-Length", str(len(raw)))], raw)),
        ("deflate_raw_truncated", http_response([("Content-Type", "text/html"), ("Content-Encoding", "deflate"), ("Content-Length", str(max(1, len(raw) // 2)))], raw[: max(1, len(raw) // 2)])),
        ("gzip_private", http_response([("Content-Type", "text/html"), ("Content-Encoding", "gzip"), ("Content-Length", str(len(gz)))], gz)),
        ("gzip_truncated", http_response([("Content-Type", "text/html"), ("Content-Encoding", "gzip"), ("Content-Length", str(len(gz) // 2))], gz[: len(gz) // 2])),
        ("chunked_deflate_split", http_response([("Content-Type", "text/html"), ("Content-Encoding", "deflate"), ("Transfer-Encoding", "chunked")], chunked([wrapped[:3], wrapped[3:9], wrapped[9:]]))),
        ("chunked_raw_split", http_response([("Content-Type", "text/html"), ("Content-Encoding", "deflate"), ("Transfer-Encoding", "chunked")], chunked([raw[:2], raw[2:7], raw[7:]]))),
        ("long_reason", http_response([("Content-Type", "text/html"), ("Content-Length", "2")], b"OK", b"HTTP/1.1 200 " + b"R" * 8000)),
        ("many_headers", b"HTTP/1.1 200 OK\r\n" + b"".join([f"X-{i}: {'A'*200}\r\n".encode() for i in range(240)]) + b"Content-Type: text/html\r\nContent-Length: 2\r\n\r\nOK"),
        ("large_decoded_body", http_response([("Content-Type", "text/html"), ("Content-Encoding", "deflate"), ("Content-Length", str(len(wrapped_deflate(large))))], wrapped_deflate(large))),
    ]


def build_proxy() -> str:
    BUILD.mkdir(parents=True, exist_ok=True)
    cmd = [
        "cmake", "-S", str(SRC / "services/proxy"), "-B", str(BUILD),
        "-DCMAKE_BUILD_TYPE=Debug",
        "-DCMAKE_CXX_FLAGS=-fsanitize=address,undefined -fno-omit-frame-pointer",
        "-DCMAKE_EXE_LINKER_FLAGS=-fsanitize=address,undefined",
    ]
    a = subprocess.run(cmd, text=True, capture_output=True)
    b = subprocess.run(["cmake", "--build", str(BUILD), "--parallel", "2"], text=True, capture_output=True)
    return f"configure rc={a.returncode}\n{a.stdout}\n{a.stderr}\nbuild rc={b.returncode}\n{b.stdout}\n{b.stderr}\n"


def serve_once(port: int, response: bytes, seen: Path) -> threading.Thread:
    def run() -> None:
        with socket.socket() as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(("127.0.0.1", port))
            s.listen(1)
            conn, _ = s.accept()
            with conn:
                req = conn.recv(8192)
                seen.write_bytes(req)
                conn.sendall(response)
                time.sleep(0.05)
    t = threading.Thread(target=run, daemon=True)
    t.start()
    return t


def request_proxy(port: int) -> bytes:
    data = bytearray()
    with socket.create_connection(("127.0.0.1", port), timeout=2) as s:
        s.settimeout(2)
        s.sendall(b"GET / HTTP/1.1\r\nHost: edge.local\r\nAccept: text/html\r\nConnection: close\r\n\r\n")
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
    OUT.mkdir(parents=True, exist_ok=True)
    lines = [build_proxy()]
    for idx, (name, response) in enumerate(cases()):
        backend_port = 19081
        proxy_port = 19080
        seen = OUT / f"{idx:02d}_{name}_backend_request.bin"
        serve_once(backend_port, response, seen)
        env = os.environ.copy()
        env.update({
            "P1GROXY_LISTEN_HOST": "127.0.0.1",
            "P1GROXY_LISTEN_PORT": str(proxy_port),
            "P1GROXY_UPSTREAM_HOST": "127.0.0.1",
            "P1GROXY_UPSTREAM_PORT": str(backend_port),
            "P1GROXY_SOCKET_TIMEOUT_SECONDS": "2",
            "ASAN_OPTIONS": "abort_on_error=1:detect_leaks=0:symbolize=1",
        })
        proc = subprocess.Popen([str(PROXY)], cwd=ATT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        time.sleep(0.25)
        try:
            try:
                client_resp = request_proxy(proxy_port)
            except Exception as e:
                client_resp = f"CLIENT_ERROR {type(e).__name__}: {e}".encode()
            time.sleep(0.25)
            rc = proc.poll()
            if rc is None:
                proc.terminate()
                try:
                    proc.wait(timeout=1)
                except subprocess.TimeoutExpired:
                    proc.kill()
            log = proc.stdout.read() if proc.stdout else b""
            (OUT / f"{idx:02d}_{name}_client.bin").write_bytes(client_resp)
            (OUT / f"{idx:02d}_{name}_proxy.log").write_bytes(log)
            first = client_resp.split(b"\r\n", 1)[0].decode("latin1", "replace")
            bad = b"ERROR: AddressSanitizer" in log or b"runtime error:" in log or b"R3CTF" in client_resp or b"r3ctf" in client_resp
            lines.append(f"{idx:02d} {name} rc={rc} first={first!r} bad={bad} log_bytes={len(log)} resp_bytes={len(client_resp)}")
        finally:
            if proc.poll() is None:
                proc.kill()
    LOG.write_text("\n".join(lines) + "\n")
    print(LOG.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
