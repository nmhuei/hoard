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
OUT = ATTEMPT / "outer_inner_whws_runtime_diff"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
OUTER = ATTEMPT / "handout_peek.tCNkO9" / "dist" / "bin" / "whws"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
LOCAL_FLAG = "NHNC{OUTER_INNER_DIFF_LOCAL_FLAG}"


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


def prepare_runtime(label: str) -> tuple[Path, Path]:
    runtime = OUT / label / "runtime"
    sock_path = OUT / label / "sock" / "whws.sock"
    if (OUT / label).exists():
        shutil.rmtree(OUT / label)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (runtime / sub).mkdir(parents=True, exist_ok=True)
    sock_path.parent.mkdir(parents=True, exist_ok=True)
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
            (f"diff-{label}", f"outer-inner runtime diff {label}", "codex09", 1),
        )
        db.commit()
    finally:
        db.close()
    return runtime, sock_path


def start_stack(label: str, binary: Path, port: int, runtime: Path, sock_path: Path) -> subprocess.Popen:
    name = f"whcms-codex09-diff-{label}"
    out_dir = OUT / label
    run(["docker", "rm", "-f", name], timeout=20)
    script = f"""
set -euo pipefail
cp /work/{binary.relative_to(CHAL)} /tmp/whws_test
chmod 755 /tmp/whws_test
rm -f /work/{sock_path.relative_to(CHAL)}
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
export WS_SOCKET_PATH=/work/{sock_path.relative_to(CHAL)}
mkdir -p /app/data /app/config /app/logs /app/uploads /run/whcms
chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms
gosu whcms /app/bin/whcms-signer >/work/{rel(out_dir / 'signer.stdout')} 2>/work/{rel(out_dir / 'signer.stderr')} &
gosu whcms /tmp/whws_test >/work/{rel(out_dir / 'whws.stdout')} 2>/work/{rel(out_dir / 'whws.stderr')} &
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


def read_available(sock: socket.socket, seconds: float = 1.0) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks: list[bytes] = []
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


def ws_frame(payload: bytes, masked: bool = True, opcode: int = 1) -> bytes:
    first = bytes([0x80 | opcode])
    n = len(payload)
    if n < 126:
        hdr = first + bytes([(0x80 if masked else 0) | n])
    elif n < 65536:
        hdr = first + bytes([(0x80 if masked else 0) | 126]) + n.to_bytes(2, "big")
    else:
        hdr = first + bytes([(0x80 if masked else 0) | 127]) + n.to_bytes(8, "big")
    if not masked:
        return hdr + payload
    mask = b"ABCD"
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def ws_request(
    path: str,
    upgrade: str = "websocket",
    key_mode: str = "valid",
    include_ws_version: bool = True,
    after_headers: bytes = b"",
    early: bool = False,
) -> bytes:
    if key_mode == "valid":
        key = base64.b64encode(os.urandom(16)).decode()
    elif key_mode == "short":
        key = base64.b64encode(b"x").decode()
    elif key_mode == "empty":
        key = ""
    else:
        key = None
    headers = [
        f"GET {path} HTTP/1.1",
        "Host: 127.0.0.1",
        "Connection: keep-alive, Upgrade",
        f"Upgrade: {upgrade}",
    ]
    if key is not None:
        headers.append(f"Sec-WebSocket-Key: {key}")
    if include_ws_version:
        headers.append("Sec-WebSocket-Version: 13")
    raw = "\r\n".join(headers).encode() + b"\r\n\r\n"
    if early:
        raw += after_headers
    return raw


def do_case(port: int, case: dict) -> dict:
    req = ws_request(
        case.get("path", "/ws"),
        upgrade=case.get("upgrade", "websocket"),
        key_mode=case.get("key_mode", "valid"),
        include_ws_version=case.get("include_ws_version", True),
        after_headers=case.get("payload", b""),
        early=case.get("early", False),
    )
    raw = b""
    err = ""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=4.0) as sock:
            sock.settimeout(4.0)
            sock.sendall(req)
            raw = read_available(sock, case.get("initial_wait", 0.65))
            if case.get("payload") and not case.get("early"):
                try:
                    sock.sendall(case["payload"])
                    raw += read_available(sock, case.get("after_wait", 1.2))
                except OSError as exc:
                    err = f"send-after-error:{exc!r}"
    except OSError as exc:
        err = f"connect-or-read-error:{exc!r}"
    text = raw[:2048].decode("utf-8", "replace")
    return {
        "label": case["label"],
        "path": case.get("path", "/ws"),
        "upgrade": case.get("upgrade", "websocket"),
        "key_mode": case.get("key_mode", "valid"),
        "early": bool(case.get("early", False)),
        "payload_len": len(case.get("payload", b"")),
        "error": err,
        "raw_len": len(raw),
        "raw_hex_prefix": raw[:512].hex(),
        "raw_text_prefix": text,
        "has_101": b" 101 " in raw or b" 101 Switching" in raw,
        "has_ready": b'"type":"ready"' in raw or b'"type": "ready"' in raw,
        "has_auth_required": b"auth required" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_unknown_type": b"unknown type" in raw,
        "has_process_ok": b'"type":"process","ok":true' in raw or b'"type": "process", "ok": true' in raw,
        "has_flag": b"NHNC{" in raw or LOCAL_FLAG.encode() in raw,
    }


def wait_http(port: int) -> bool:
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=1.0) as sock:
            sock.sendall(b"GET / HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            return b"200 OK" in sock.recv(4096)
    except OSError:
        return False


def wait_ready(proc: subprocess.Popen, port: int, sock_path: Path) -> tuple[bool, list[dict]]:
    deadline = time.time() + 95
    readiness_rows: list[dict] = []
    while time.time() < deadline:
        if proc.poll() is not None:
            readiness_rows.append({"state": "container-exited", "returncode": proc.returncode})
            return False, readiness_rows
        http_ok = wait_http(port)
        sock_ok = sock_path.exists()
        if http_ok and sock_ok:
            row = do_case(port, {"label": "readiness websocket", "payload": b"", "initial_wait": 0.8})
            readiness_rows.append(row)
            if row["has_101"] and row["has_ready"]:
                return True, readiness_rows
        else:
            readiness_rows.append({"state": "waiting", "http_ok": http_ok, "sock_ok": sock_ok})
        time.sleep(0.5)
    return False, readiness_rows[-20:]


def read_text(path: Path, limit: int = 6000) -> str:
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return ""
    return data[:limit].decode("utf-8", "replace")


def probe_one(label: str, binary: Path) -> dict:
    runtime, sock_path = prepare_runtime(label)
    port = free_port()
    proc = start_stack(label, binary, port, runtime, sock_path)
    nonce = f"codex09diff{label}{int(time.time())}"
    msg = json.dumps({"type": "message", "text": nonce}, separators=(",", ":")).encode()
    procmsg = json.dumps({"type": "process", "name": nonce, "folder": nonce}, separators=(",", ":")).encode()
    cases = [
        {"label": "handshake only"},
        {"label": "framed message", "payload": ws_frame(msg)},
        {"label": "framed process", "payload": ws_frame(procmsg)},
        {"label": "raw json message after 101", "payload": msg + b"\n"},
        {"label": "early framed message in upgrade head", "payload": ws_frame(msg), "early": True},
        {"label": "early framed process in upgrade head", "payload": ws_frame(procmsg), "early": True},
        {"label": "two early frames message then process", "payload": ws_frame(msg) + ws_frame(procmsg), "early": True},
        {"label": "unmasked framed process", "payload": ws_frame(procmsg, masked=False)},
        {"label": "short websocket key framed process", "key_mode": "short", "payload": ws_frame(procmsg)},
        {"label": "missing websocket key framed process", "key_mode": "missing", "payload": ws_frame(procmsg)},
        {"label": "custom upgrade with websocket fields raw process", "upgrade": "whcms", "payload": procmsg + b"\n"},
        {"label": "custom upgrade with websocket fields framed process", "upgrade": "whcms", "payload": ws_frame(procmsg)},
        {"label": "debug query framed process", "path": "/ws?debug=1", "payload": ws_frame(procmsg)},
        {"label": "root upgrade framed process", "path": "/", "payload": ws_frame(procmsg)},
        {"label": "dot segment upgrade framed process", "path": "/ws/%2e%2e/debug", "payload": ws_frame(procmsg)},
    ]
    rows: list[dict] = []
    ready = False
    readiness_rows: list[dict] = []
    try:
        ready, readiness_rows = wait_ready(proc, port, sock_path)
        if ready:
            rows = [do_case(port, case) for case in cases]
    finally:
        name = f"whcms-codex09-diff-{label}"
        run(["docker", "rm", "-f", name], timeout=20)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    out_dir = OUT / label
    summary = {
        "label": label,
        "binary": str(binary),
        "port": port,
        "nonce": nonce,
        "ready": ready,
        "readiness_rows_tail": readiness_rows[-8:],
        "case_count": len(rows),
        "accepted_101": [r["label"] for r in rows if r["has_101"]],
        "ready_labels": [r["label"] for r in rows if r["has_ready"]],
        "auth_required_labels": [r["label"] for r in rows if r["has_auth_required"]],
        "not_allowed_labels": [r["label"] for r in rows if r["has_not_allowed"]],
        "process_ok_labels": [r["label"] for r in rows if r["has_process_ok"]],
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "errors": [r for r in rows if r["error"]],
        "stdout_prefixes": {
            "whws": read_text(out_dir / "whws.stdout"),
            "whws_stderr": read_text(out_dir / "whws.stderr"),
            "web_stderr": read_text(out_dir / "web.stderr"),
            "docker_stderr": read_text(out_dir / "docker.stderr"),
        },
        "rows": rows,
    }
    (out_dir / "report.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "summary.json").write_text(
        json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=2) + "\n"
    )
    return summary


def compare(outer: dict, inner: dict) -> dict:
    outer_map = {r["label"]: r for r in outer.get("rows", [])}
    inner_map = {r["label"]: r for r in inner.get("rows", [])}
    labels = sorted(set(outer_map) | set(inner_map))
    diffs = []
    keys = [
        "has_101",
        "has_ready",
        "has_auth_required",
        "has_not_allowed",
        "has_unknown_type",
        "has_process_ok",
        "has_flag",
        "raw_len",
    ]
    for label in labels:
        o = outer_map.get(label, {})
        i = inner_map.get(label, {})
        changed = {k: [o.get(k), i.get(k)] for k in keys if o.get(k) != i.get(k)}
        if changed:
            diffs.append({"label": label, "changed": changed, "outer_error": o.get("error"), "inner_error": i.get("error")})
    return {
        "outer_ready": outer.get("ready"),
        "inner_ready": inner.get("ready"),
        "outer_flag_labels": outer.get("flag_labels", []),
        "inner_flag_labels": inner.get("flag_labels", []),
        "outer_process_ok_labels": outer.get("process_ok_labels", []),
        "inner_process_ok_labels": inner.get("process_ok_labels", []),
        "behavior_diff_count": len(diffs),
        "diffs": diffs,
    }


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    if not OUTER.exists():
        raise FileNotFoundError(OUTER)
    if not INNER.exists():
        raise FileNotFoundError(INNER)
    results = {
        "outer": probe_one("outer", OUTER),
        "inner": probe_one("inner", INNER),
    }
    results["comparison"] = compare(results["outer"], results["inner"])
    (OUT / "report.json").write_text(json.dumps(results, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(results["comparison"], indent=2) + "\n")
    print(json.dumps(results["comparison"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
