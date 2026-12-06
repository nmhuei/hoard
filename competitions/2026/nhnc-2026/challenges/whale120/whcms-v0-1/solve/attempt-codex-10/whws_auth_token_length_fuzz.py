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
OUT_REL = ATTEMPT_REL / "whws_auth_token_length_fuzz"
BOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def run_outer() -> int:
    out = HOST_CHAL / OUT_REL
    out.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(BOX),
        str(HOST_CHAL),
        "python3",
        str(Path("/work") / ATTEMPT_REL / "whws_auth_token_length_fuzz.py"),
        "--inside",
    ]
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=180)
    (out / "sandbox.stdout").write_text(proc.stdout)
    (out / "sandbox.stderr").write_text(proc.stderr)
    summary_path = out / "summary.json"
    summary = json.loads(summary_path.read_text()) if summary_path.exists() else {"missing_summary": True}
    summary["outer_returncode"] = proc.returncode
    summary["sandbox_stderr_tail"] = proc.stderr[-2000:]
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if proc.returncode == 0 else 1


def ws_frame(payload: bytes) -> bytes:
    mask = b"AUTH"
    n = len(payload)
    head = b"\x81"
    if n < 126:
        hdr = head + bytes([0x80 | n])
    elif n < 65536:
        hdr = head + bytes([0x80 | 126]) + n.to_bytes(2, "big")
    else:
        hdr = head + bytes([0x80 | 127]) + n.to_bytes(8, "big")
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def handshake() -> bytes:
    key = base64.b64encode(os.urandom(16))
    return (
        b"GET /ws HTTP/1.1\r\n"
        b"Host: whcms.local\r\n"
        b"Upgrade: websocket\r\n"
        b"Connection: Upgrade\r\n"
        b"Sec-WebSocket-Key: " + key + b"\r\n"
        b"Sec-WebSocket-Version: 13\r\n\r\n"
    )


def recv_some(sock: socket.socket, seconds: float = 0.6, limit: int = 131072) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks = []
    total = 0
    while time.time() < deadline and total < limit:
        try:
            data = sock.recv(min(8192, limit - total))
            if not data:
                break
            chunks.append(data)
            total += len(data)
        except BlockingIOError:
            time.sleep(0.02)
        except OSError:
            break
    sock.setblocking(True)
    return b"".join(chunks)


def compact_json(obj: object) -> bytes:
    return json.dumps(obj, separators=(",", ":")).encode()


def b64url(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def send_case(sock_path: Path, label: str, frames: list[bytes]) -> dict:
    raw = b""
    err = ""
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(3.0)
            s.connect(str(sock_path))
            s.sendall(handshake())
            raw += recv_some(s, 0.25)
            for frame in frames:
                s.sendall(ws_frame(frame))
                raw += recv_some(s, 0.45)
    except Exception as exc:
        err = repr(exc)
    text = raw.decode("utf-8", "replace")
    return {
        "label": label,
        "frame_lens": [len(x) for x in frames],
        "error": err,
        "raw_len": len(raw),
        "has_101": b"101 Switching" in raw,
        "has_ready": b'"type":"ready"' in raw,
        "has_auth_false": b'"type":"auth","ok":false' in raw,
        "has_auth_true": b'"type":"auth","ok":true' in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_process_ok": b'"type":"process","ok":true' in raw,
        "has_flag": b"NHNC{" in raw,
        "raw_prefix": text[:800],
        "raw_hex_prefix": raw[:300].hex(),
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
    inner_src = root / "solve/attempt-codex-03/whws_inner/whws_inner.elf"
    inner = out / "whws_inner_copy.elf"
    shutil.copy2(inner_src, inner)
    inner.chmod(0o755)
    sock_path = out / "sock/whws.sock"
    env = os.environ.copy()
    env.update({
        "PUBLIC_KEY_PATH": str(out / "runtime/config/uov_public.bin"),
        "UPLOAD_DIR": str(out / "runtime/uploads"),
        "WS_SOCKET_PATH": str(sock_path),
    })
    stdout = (out / "inner.stdout").open("wb")
    stderr = (out / "inner.stderr").open("wb")
    proc = subprocess.Popen([str(inner)], env=env, stdout=stdout, stderr=stderr)
    rows = []
    proc_frame = compact_json({"type": "process", "name": "authlen"})
    try:
        wait_socket(sock_path, proc)
        def auth(token: str) -> bytes:
            return compact_json({"type": "auth", "token": token})
        canonical = b"v1|username=whale|role=admin|exp=1999999999"
        huge_user = b"v1|username=" + b"A" * 20000 + b"|role=admin|exp=1999999999"
        huge_role = b"v1|username=whale|role=" + b"B" * 20000 + b"|exp=1999999999"
        huge_extra = canonical + b"|" + b"X" * 50000
        cases = [
            ("empty_token", [auth(""), proc_frame]),
            ("one_byte_token", [auth("A"), proc_frame]),
            ("no_dot_8k", [auth("A" * 8192), proc_frame]),
            ("no_dot_70k", [auth("A" * 70000), proc_frame]),
            ("many_dots", [auth(".".join(["A" * 20] * 200)), proc_frame]),
            ("canonical_payload_zero_sig", [auth(b64url(canonical) + "." + "00" * 40), proc_frame]),
            ("canonical_payload_huge_sig", [auth(b64url(canonical) + "." + "f" * 20000), proc_frame]),
            ("huge_username_payload_zero_sig", [auth(b64url(huge_user) + "." + "00" * 40), proc_frame]),
            ("huge_role_payload_zero_sig", [auth(b64url(huge_role) + "." + "00" * 40), proc_frame]),
            ("huge_extra_payload_zero_sig", [auth(b64url(huge_extra) + "." + "00" * 40), proc_frame]),
            ("top_level_huge_username", [compact_json({"type": "auth", "username": "A" * 50000, "role": "admin", "token": "bad"}), proc_frame]),
            ("top_level_huge_role", [compact_json({"type": "auth", "username": "whale", "role": "B" * 50000, "token": "bad"}), proc_frame]),
            ("invalid_json_hidden_huge_token", [b'{"pad":"' + b'A' * 20000 + b'","type":"auth","token":"' + b'B' * 20000 + b'"}', proc_frame]),
            ("escaped_nul_in_token", [b'{"type":"auth","token":"AAAA\\u0000BBBB.' + b'0' * 80 + b'"}', proc_frame]),
        ]
        for label, frames in cases:
            before = proc.poll()
            row = send_case(sock_path, label, frames)
            time.sleep(0.05)
            row["parent_alive_after"] = proc.poll() is None
            row["parent_returncode_before"] = before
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
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "auth_true_labels": [r["label"] for r in rows if r["has_auth_true"]],
        "process_ok_labels": [r["label"] for r in rows if r["has_process_ok"]],
        "parent_died_labels": [r["label"] for r in rows if not r["parent_alive_after"]],
        "error_labels": [r["label"] for r in rows if r["error"]],
        "interesting_labels": [
            r["label"] for r in rows
            if r["has_flag"] or r["has_auth_true"] or r["has_process_ok"] or not r["parent_alive_after"] or r["error"]
        ],
        "stderr_tail": stderr_text[-2000:],
        "stdout_tail": stdout_text[-2000:],
        "rows": rows,
    }
    (out / "report.json").write_text(json.dumps({"rows": rows, "stdout": stdout_text, "stderr": stderr_text}, indent=2) + "\n")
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
