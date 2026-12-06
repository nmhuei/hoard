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
OUT = ATTEMPT / "outer_whws_path_sensitivity_probe"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
OUTER = ATTEMPT / "handout_peek.tCNkO9" / "dist" / "bin" / "whws"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
LOCAL_FLAG = "NHNC{OUTER_PATH_LOCAL_FLAG}"


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=docker_env(),
        timeout=timeout,
    )


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def free_port() -> int:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def prepare_runtime(label: str) -> Path:
    runtime = OUT / label / "runtime"
    if (OUT / label).exists():
        shutil.rmtree(OUT / label)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (runtime / sub).mkdir(parents=True, exist_ok=True)
    for source_rel in [
        "data/whcms.sqlite",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
        "run/signer_secret",
    ]:
        dst = runtime / source_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / source_rel, dst)
    db = sqlite3.connect(runtime / "data" / "whcms.sqlite")
    try:
        db.execute(
            "insert into posts(title, body, author, public, created_at) values(?,?,?,?,datetime('now'))",
            (f"path-{label}", f"path sensitivity {label}", "codex09", 1),
        )
        db.commit()
    finally:
        db.close()
    return runtime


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
            time.sleep(0.04)
        except OSError:
            break
    sock.setblocking(True)
    return b"".join(chunks)


def ws_frame(payload: bytes) -> bytes:
    mask = b"WXYZ"
    n = len(payload)
    if n < 126:
        hdr = b"\x81" + bytes([0x80 | n])
    else:
        hdr = b"\x81\xfe" + n.to_bytes(2, "big")
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def ws_probe(port: int, payload: bytes = b"") -> dict:
    key = base64.b64encode(os.urandom(16)).decode()
    req = (
        "GET /ws HTTP/1.1\r\n"
        "Host: 127.0.0.1\r\n"
        "Connection: Upgrade\r\n"
        "Upgrade: websocket\r\n"
        f"Sec-WebSocket-Key: {key}\r\n"
        "Sec-WebSocket-Version: 13\r\n"
        "\r\n"
    ).encode()
    raw = b""
    err = ""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=3.0) as sock:
            sock.sendall(req)
            raw = read_available(sock, 0.8)
            if payload:
                sock.sendall(payload)
                raw += read_available(sock, 1.0)
    except OSError as exc:
        err = repr(exc)
    return {
        "error": err,
        "raw_len": len(raw),
        "raw_text_prefix": raw[:512].decode("utf-8", "replace"),
        "raw_hex_prefix": raw[:512].hex(),
        "has_101": b" 101 " in raw or b" 101 Switching" in raw,
        "has_ready": b'"type":"ready"' in raw or b'"type": "ready"' in raw,
        "has_auth_required": b"auth required" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_flag": b"NHNC{" in raw or LOCAL_FLAG.encode() in raw,
    }


def http_ok(port: int) -> bool:
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=1.0) as sock:
            sock.sendall(b"GET / HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            return b"200 OK" in sock.recv(4096)
    except OSError:
        return False


def read_file(path: Path, limit: int = 8000) -> str:
    try:
        return path.read_bytes()[:limit].decode("utf-8", "replace")
    except FileNotFoundError:
        return ""


def start_variant(label: str, runtime: Path, port: int, launch_mode: str) -> subprocess.Popen:
    name = f"whcms-codex09-path-{label}"
    out_dir = OUT / label
    run(["docker", "rm", "-f", name], timeout=15)
    if launch_mode == "installed":
        setup = "sha256sum /app/bin/whws >/work/%s\nWHWS_CMD=/app/bin/whws" % rel(out_dir / "image_whws.sha256")
    elif launch_mode == "copy_app":
        setup = (
            f"cp /work/{rel(OUTER)} /app/bin/whws_copy\n"
            "chmod 755 /app/bin/whws_copy\n"
            "sha256sum /app/bin/whws_copy >/work/%s\n"
            "WHWS_CMD=/app/bin/whws_copy"
        ) % rel(out_dir / "image_whws.sha256")
    elif launch_mode == "copy_tmp":
        setup = (
            f"cp /work/{rel(OUTER)} /tmp/whws_test\n"
            "chmod 755 /tmp/whws_test\n"
            "sha256sum /tmp/whws_test >/work/%s\n"
            "WHWS_CMD=/tmp/whws_test"
        ) % rel(out_dir / "image_whws.sha256")
    else:
        raise ValueError(launch_mode)
    script = f"""
set -euo pipefail
{setup}
printf '%s\\n' '{LOCAL_FLAG}' >/flag.txt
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
export WS_SOCKET_PATH=/run/whcms/whws.sock
mkdir -p /app/data /app/config /app/logs /app/uploads /run/whcms
chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms
gosu whcms /app/bin/whcms-signer >/work/{rel(out_dir / 'signer.stdout')} 2>/work/{rel(out_dir / 'signer.stderr')} &
gosu whcms "$WHWS_CMD" >/work/{rel(out_dir / 'whws.stdout')} 2>/work/{rel(out_dir / 'whws.stderr')} &
echo "$! $WHWS_CMD" >/work/{rel(out_dir / 'whws.pidcmd')}
gosu whcms /app/bin/whcms-web >/work/{rel(out_dir / 'web.stdout')} 2>/work/{rel(out_dir / 'web.stderr')} &
wait
"""
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        name,
        "-p",
        f"127.0.0.1:{port}:3000",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{runtime / 'data'}:/app/data",
        "-v",
        f"{runtime / 'config'}:/app/config",
        "-v",
        f"{runtime / 'logs'}:/app/logs",
        "-v",
        f"{runtime / 'uploads'}:/app/uploads",
        "-v",
        f"{runtime / 'run'}:/run/whcms",
        "--platform",
        "linux/amd64",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        script,
    ]
    return subprocess.Popen(
        cmd,
        stdout=(out_dir / "docker.stdout").open("wb"),
        stderr=(out_dir / "docker.stderr").open("wb"),
        env=docker_env(),
    )


def docker_ps(name: str) -> str:
    cp = run(["docker", "exec", name, "bash", "-lc", "ps -ef | grep -E 'whws|whcms-web|whcms-signer' | grep -v grep; ls -l /run/whcms"], timeout=10)
    return (cp.stdout + cp.stderr)[:8000]


def probe_variant(label: str, launch_mode: str) -> dict:
    runtime = prepare_runtime(label)
    port = free_port()
    proc = start_variant(label, runtime, port, launch_mode)
    name = f"whcms-codex09-path-{label}"
    nonce = f"codex09path{label}{int(time.time())}"
    payload = ws_frame(json.dumps({"type": "message", "text": nonce}, separators=(",", ":")).encode())
    observations = []
    try:
        deadline = time.time() + 35
        while time.time() < deadline:
            row = {
                "t": round(time.time(), 3),
                "http_ok": http_ok(port),
                "sock_exists": (runtime / "run" / "whws.sock").exists(),
                "ws": ws_probe(port, payload),
            }
            observations.append(row)
            if row["ws"]["has_101"] and row["ws"]["has_ready"]:
                break
            time.sleep(1.0)
        ps = docker_ps(name)
    finally:
        run(["docker", "rm", "-f", name], timeout=20)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    out_dir = OUT / label
    summary = {
        "label": label,
        "launch_mode": launch_mode,
        "port": port,
        "nonce": nonce,
        "ready": any(o["ws"]["has_101"] and o["ws"]["has_ready"] for o in observations),
        "flag_seen": any(o["ws"]["has_flag"] for o in observations),
        "observations_tail": observations[-8:],
        "container_ps": ps,
        "image_whws_sha256": read_file(out_dir / "image_whws.sha256"),
        "logs": {
            "whws_stdout": read_file(out_dir / "whws.stdout"),
            "whws_stderr": read_file(out_dir / "whws.stderr"),
            "web_stderr": read_file(out_dir / "web.stderr"),
            "docker_stderr": read_file(out_dir / "docker.stderr"),
        },
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    variants = [
        ("installed_app_path", "installed"),
        ("copy_app_path", "copy_app"),
        ("copy_tmp_path", "copy_tmp"),
    ]
    summaries = [probe_variant(label, mode) for label, mode in variants]
    comparison = {
        "ready_variants": [s["label"] for s in summaries if s["ready"]],
        "flag_variants": [s["label"] for s in summaries if s["flag_seen"]],
        "sha256": {s["label"]: s["image_whws_sha256"].strip() for s in summaries},
        "ps": {s["label"]: s["container_ps"] for s in summaries},
    }
    report = {"comparison": comparison, "summaries": summaries}
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(comparison, indent=2) + "\n")
    print(json.dumps(comparison, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
