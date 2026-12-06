#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import os
import shutil
import signal
import socket
import subprocess
import time
from pathlib import Path


HOST_CHAL = Path(__file__).resolve().parents[2]
ATTEMPT_REL = Path("solve/attempt-codex-10")
OUT_REL = ATTEMPT_REL / "native_parser_escape_probe"
BOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def run_outer() -> int:
    out = HOST_CHAL / OUT_REL
    out.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(BOX),
        str(HOST_CHAL),
        "python3",
        str(Path("/work") / ATTEMPT_REL / "native_parser_escape_probe.py"),
        "--inside",
    ]
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=160)
    (out / "sandbox.stdout").write_text(proc.stdout)
    (out / "sandbox.stderr").write_text(proc.stderr)
    summary_path = out / "summary.json"
    summary = json.loads(summary_path.read_text()) if summary_path.exists() else {"missing_summary": True}
    summary["outer_returncode"] = proc.returncode
    summary["sandbox_stderr_tail"] = proc.stderr[-2000:]
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if proc.returncode == 0 else 1


def recv_some(sock: socket.socket, seconds: float = 0.45) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks: list[bytes] = []
    while time.time() < deadline:
        try:
            data = sock.recv(8192)
            if not data:
                break
            chunks.append(data)
        except BlockingIOError:
            time.sleep(0.02)
        except OSError:
            break
    sock.setblocking(True)
    return b"".join(chunks)


def ws_frame(payload: bytes, opcode: int = 0x1) -> bytes:
    mask = b"ESC!"
    n = len(payload)
    head = bytes([0x80 | opcode])
    if n < 126:
        head += bytes([0x80 | n])
    else:
        head += bytes([0x80 | 126]) + n.to_bytes(2, "big")
    return head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def handshake() -> bytes:
    key = base64.b64encode(os.urandom(16))
    return b"\r\n".join(
        [
            b"GET /ws HTTP/1.1",
            b"Host: whcms.local",
            b"Upgrade: websocket",
            b"Connection: Upgrade",
            b"Sec-WebSocket-Key: " + key,
            b"Sec-WebSocket-Version: 13",
            b"",
            b"",
        ]
    )


def send_payload(sock_path: Path, payload: bytes) -> dict:
    raw = b""
    error = ""
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(3.0)
            s.connect(str(sock_path))
            s.sendall(handshake())
            raw += recv_some(s, 0.3)
            s.sendall(ws_frame(payload))
            raw += recv_some(s, 0.7)
    except Exception as exc:
        error = repr(exc)
    text = raw.decode("utf-8", "replace")
    return {
        "payload": payload.decode("utf-8", "replace"),
        "payload_hex": payload.hex(),
        "error": error,
        "raw_len": len(raw),
        "response_prefix": text[:1200],
        "has_ready": b'"type":"ready"' in raw,
        "has_bad_request": b"bad request" in raw,
        "has_auth_required": b"auth required" in raw,
        "has_auth_false": b'"type":"auth","ok":false' in raw,
        "has_auth_true": b'"type":"auth","ok":true' in raw,
        "has_empty_message": b"empty message" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_unknown_type": b"unknown type" in raw,
        "has_process_false": b'"type":"process","ok":false' in raw,
        "has_process_true": b'"type":"process","ok":true' in raw,
        "has_flag": b"NHNC{" in raw,
    }


def wait_socket(sock_path: Path, proc: subprocess.Popen, timeout: float = 8.0) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"whws exited early rc={proc.returncode}")
        if sock_path.exists():
            return
        time.sleep(0.05)
    raise RuntimeError("whws socket did not appear")


def run_inside() -> int:
    root = Path("/work")
    out = root / OUT_REL
    if out.exists():
        shutil.rmtree(out)
    (out / "runtime/uploads/whale").mkdir(parents=True, exist_ok=True)
    (out / "runtime/config").mkdir(parents=True, exist_ok=True)
    (out / "sock").mkdir(parents=True, exist_ok=True)
    shutil.copy2(root / "solve/attempt-codex-03/docker_runtime_samples/run-0/config/uov_public.bin", out / "runtime/config/uov_public.bin")
    inner = out / "whws_inner_copy.elf"
    shutil.copy2(root / "solve/attempt-codex-03/whws_inner/whws_inner.elf", inner)
    inner.chmod(0o755)
    sock_path = out / "sock/whws.sock"
    env = os.environ.copy()
    env.update(
        {
            "PUBLIC_KEY_PATH": str(out / "runtime/config/uov_public.bin"),
            "UPLOAD_DIR": str(out / "runtime/uploads"),
            "WS_SOCKET_PATH": str(sock_path),
        }
    )
    stdout = (out / "inner.stdout").open("wb")
    stderr = (out / "inner.stderr").open("wb")
    proc = subprocess.Popen([str(inner)], env=env, stdout=stdout, stderr=stderr)
    rows: list[dict] = []
    try:
        wait_socket(sock_path, proc)
        cases: list[tuple[str, bytes]] = [
            ("control_process", b'{"type":"process","name":"escprobe"}'),
            ("control_message", b'{"type":"message","text":"escprobe"}'),
            ("invalid_raw_process_substring", b'xxx "type":"process","name":"escprobe" yyy'),
            ("whitespace_type_process", b'{"type"   :   "process","name":"escprobe"}'),
            ("dup_auth_then_process", b'{"type":"auth","token":"bad.bad.bad","type":"process","name":"escprobe"}'),
            ("dup_process_then_auth", b'{"type":"process","name":"escprobe","type":"auth","token":"bad.bad.bad"}'),
            ("escaped_type_value_quote", b'{"type":"process\\\"","name":"escprobe","text":"tail"}'),
            ("escaped_message_quote", b'{"type":"message","text":"aa\\\"bb","name":"escprobe"}'),
            ("embedded_type_in_valid_string", b'{"note":"\\\"type\\\":\\\"process\\\",\\\"name\\\":\\\"escprobe\\\"","type":"message","text":"hi"}'),
            ("invalid_embedded_type_before_real", b'{"note":""type":"process","name":"escprobe"","type":"message","text":"hi"}'),
            ("backslash_before_closing_quote", b'{"type":"message","text":"unterminated\\\\","name":"escprobe"}'),
            ("unicode_escape_type", b'{"type":"pro\\u0063ess","name":"escprobe"}'),
            ("key_spacing_token", b'{"type":"auth","token"   :   "bad.bad.bad"}'),
            ("raw_auth_substring", b'garbage "type":"auth","token":"bad.bad.bad"'),
        ]
        for label, payload in cases:
            row = send_payload(sock_path, payload)
            row["label"] = label
            row["parent_alive_after"] = proc.poll() is None
            rows.append(row)
            if proc.poll() is not None:
                break
    finally:
        if proc.poll() is None:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=2)
        stdout.close()
        stderr.close()

    stdout_text = (out / "inner.stdout").read_text(errors="replace")
    stderr_text = (out / "inner.stderr").read_text(errors="replace")
    summary = {
        "case_count": len(rows),
        "auth_true_labels": [r["label"] for r in rows if r["has_auth_true"]],
        "process_true_labels": [r["label"] for r in rows if r["has_process_true"]],
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "parent_died_labels": [r["label"] for r in rows if not r["parent_alive_after"]],
        "class_by_label": {
            r["label"]: [
                k.removeprefix("has_")
                for k, v in r.items()
                if k.startswith("has_") and v is True
            ]
            for r in rows
        },
        "stdout_tail": stdout_text[-1200:],
        "stderr_tail": stderr_text[-1200:],
    }
    (out / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--inside", action="store_true")
    args = ap.parse_args()
    return run_inside() if args.inside else run_outer()


if __name__ == "__main__":
    raise SystemExit(main())
