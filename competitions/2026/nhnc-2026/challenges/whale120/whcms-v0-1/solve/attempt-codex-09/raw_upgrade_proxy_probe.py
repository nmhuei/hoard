#!/usr/bin/env python3
from __future__ import annotations

import base64
import contextlib
import json
import os
import shutil
import socket
import sqlite3
import subprocess
import time
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "raw_upgrade_proxy_probe"
RUNTIME = OUT / "runtime"
SOCK = OUT / "sock" / "whws.sock"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
NAME = "whcms-codex09-raw-upgrade"


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env(), timeout=timeout)


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def free_port() -> int:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def prepare() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCK.parent.mkdir(parents=True, exist_ok=True)
    for source_rel in [
        "data/whcms.sqlite",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
        "run/signer_secret",
    ]:
        dst = RUNTIME / source_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / source_rel, dst)
    db = sqlite3.connect(RUNTIME / "data" / "whcms.sqlite")
    try:
        db.execute(
            "insert into posts(title, body, author, public, created_at) values(?,?,?,?,datetime('now'))",
            ("raw-upgrade-control", "raw-upgrade-body", "codex09", 1),
        )
        db.commit()
    finally:
        db.close()


def start_stack(port: int) -> subprocess.Popen:
    run(["docker", "rm", "-f", NAME], timeout=15)
    script = f"""
set -euo pipefail
cp /work/{INNER.relative_to(CHAL)} /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/{SOCK.relative_to(CHAL)}
printf '%s\\n' 'NHNC{{RAW_UPGRADE_LOCAL_FLAG}}' >/flag.txt
chown root:root /flag.txt
chmod 0400 /flag.txt
export APP_ROOT=/app
export DATA_DIR=/app/data
export CONFIG_DIR=/app/config
export LOG_DIR=/app/logs
export UPLOAD_DIR=/app/uploads
export DB_PATH=/app/data/whcms.sqlite
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export PRIVATE_KEY_PATH=/run/whcms/uov_private.json
export SIGNER_SECRET_PATH=/run/whcms/signer_secret
export SIGNER_URL=http://127.0.0.1:9100
export HTTP_PORT=3000
export SIGNER_PORT=9100
export WS_SOCKET_PATH=/work/{SOCK.relative_to(CHAL)}
mkdir -p /app/data /app/config /app/logs /app/uploads /run/whcms
chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms
gosu whcms /app/bin/whcms-signer >/work/{rel(OUT / 'signer.stdout')} 2>/work/{rel(OUT / 'signer.stderr')} &
gosu whcms /tmp/whws_inner >/work/{rel(OUT / 'whws.stdout')} 2>/work/{rel(OUT / 'whws.stderr')} &
gosu whcms /app/bin/whcms-web >/work/{rel(OUT / 'web.stdout')} 2>/work/{rel(OUT / 'web.stderr')} &
wait
"""
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        NAME,
        "-p",
        f"127.0.0.1:{port}:3000",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{RUNTIME / 'data'}:/app/data",
        "-v",
        f"{RUNTIME / 'config'}:/app/config",
        "-v",
        f"{RUNTIME / 'logs'}:/app/logs",
        "-v",
        f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v",
        f"{RUNTIME / 'run'}:/run/whcms",
        "--platform",
        "linux/amd64",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        script,
    ]
    return subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"), env=docker_env())


def wait_ready(proc: subprocess.Popen, port: int) -> None:
    deadline = time.time() + 70
    http_ok = False
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"container exited before HTTP was ready rc={proc.returncode}")
        if not http_ok:
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=1.0) as sock:
                    sock.sendall(b"GET / HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
                    if b"200 OK" in sock.recv(4096):
                        http_ok = True
            except OSError:
                pass
        if http_ok and SOCK.exists():
            time.sleep(0.4)
            return
        time.sleep(0.25)
    raise RuntimeError("web not ready")


def ws_frame(payload: bytes) -> bytes:
    mask = b"ABCD"
    first = bytes([0x81])
    n = len(payload)
    if n < 126:
        hdr = first + bytes([0x80 | n])
    elif n < 65536:
        hdr = first + bytes([0x80 | 126]) + n.to_bytes(2, "big")
    else:
        hdr = first + bytes([0x80 | 127]) + n.to_bytes(8, "big")
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    return hdr + mask + masked


def read_available(sock: socket.socket, seconds: float = 1.0) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks = []
    while time.time() < deadline:
        try:
            chunk = sock.recv(8192)
            if not chunk:
                break
            chunks.append(chunk)
        except BlockingIOError:
            time.sleep(0.05)
        except OSError:
            break
    sock.setblocking(True)
    return b"".join(chunks)


def do_case(port: int, path: str, upgrade: str, after_headers: bytes, label: str) -> dict:
    key = base64.b64encode(os.urandom(16)).decode()
    headers = [
        f"GET {path} HTTP/1.1",
        "Host: 127.0.0.1",
        "Connection: Upgrade",
        f"Upgrade: {upgrade}",
    ]
    if upgrade.lower() == "websocket":
        headers.extend([f"Sec-WebSocket-Key: {key}", "Sec-WebSocket-Version: 13"])
    headers.append("\r\n")
    req = "\r\n".join(headers).encode()
    with socket.create_connection(("127.0.0.1", port), timeout=4.0) as sock:
        sock.settimeout(4.0)
        sock.sendall(req)
        raw = read_available(sock, 0.7)
        if after_headers:
            try:
                sock.sendall(after_headers)
                raw += read_available(sock, 1.2)
            except OSError:
                pass
    return {
        "label": label,
        "path": path,
        "upgrade": upgrade,
        "sent_after_len": len(after_headers),
        "raw_hex": raw[:512].hex(),
        "raw_text": raw[:512].decode("utf-8", "replace"),
        "has_101": b" 101 " in raw or b" 101 Switching" in raw,
        "has_auth_required": b"auth required" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_flag": b"NHNC{" in raw or b"RAW_UPGRADE_LOCAL_FLAG" in raw,
    }


def main() -> int:
    prepare()
    port = free_port()
    proc = start_stack(port)
    nonce = f"codex09raw{int(time.time())}"
    raw_msg = json.dumps({"type": "message", "text": nonce}).encode() + b"\n"
    raw_proc = json.dumps({"type": "process", "name": nonce}).encode() + b"\n"
    ws_msg = ws_frame(json.dumps({"type": "message", "text": nonce}).encode())
    ws_proc = ws_frame(json.dumps({"type": "process", "name": nonce}).encode())
    try:
        wait_ready(proc, port)
        cases = [
            ("/ws", "websocket", b"", "ws handshake only"),
            ("/ws", "websocket", raw_msg, "ws handshake then raw json message"),
            ("/ws", "websocket", raw_proc, "ws handshake then raw json process"),
            ("/ws", "websocket", ws_msg, "ws handshake then framed message"),
            ("/ws", "websocket", ws_proc, "ws handshake then framed process"),
            ("/", "websocket", ws_msg, "root websocket framed message"),
            ("/dashboard", "websocket", ws_msg, "dashboard websocket framed message"),
            ("/debug", "websocket", ws_msg, "debug websocket framed message"),
            ("/ws", "whcms", raw_msg, "custom upgrade raw message"),
            ("/ws", "whcms", raw_proc, "custom upgrade raw process"),
            ("/", "whcms", raw_msg, "root custom upgrade raw message"),
            ("/anything", "whcms", raw_proc, "anything custom upgrade raw process"),
        ]
        rows = [do_case(port, *case) for case in cases]
        summary = {
            "nonce": nonce,
            "port": port,
            "case_count": len(rows),
            "accepted_101": [r["label"] for r in rows if r["has_101"]],
            "auth_required_labels": [r["label"] for r in rows if r["has_auth_required"]],
            "not_allowed_labels": [r["label"] for r in rows if r["has_not_allowed"]],
            "flag_labels": [r["label"] for r in rows if r["has_flag"]],
            "rows": rows,
        }
        (OUT / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
