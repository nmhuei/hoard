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
import sys
import time
from pathlib import Path


HOST_CHAL = Path(__file__).resolve().parents[2]
ATTEMPT_REL = Path("solve/attempt-codex-10")
OUT_REL = ATTEMPT_REL / "whws_handshake_length_fuzz"
BOX = Path("/Users/jeromequeck/CTF/sandbox/box")


def run_outer() -> int:
    out = HOST_CHAL / OUT_REL
    out.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(BOX),
        str(HOST_CHAL),
        "python3",
        str(Path("/work") / ATTEMPT_REL / "whws_handshake_length_fuzz.py"),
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


def recv_some(sock: socket.socket, seconds: float = 0.4, limit: int = 65536) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks: list[bytes] = []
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


def ws_frame(payload: bytes, opcode: int = 0x1) -> bytes:
    mask = b"LEN!"
    head = bytes([0x80 | opcode])
    n = len(payload)
    if n < 126:
        hdr = head + bytes([0x80 | n])
    elif n < 65536:
        hdr = head + bytes([0x80 | 126]) + n.to_bytes(2, "big")
    else:
        hdr = head + bytes([0x80 | 127]) + n.to_bytes(8, "big")
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def make_request(path: bytes, headers: list[tuple[bytes, bytes]], final_crlf: bool = True) -> bytes:
    lines = [
        b"GET " + path + b" HTTP/1.1",
        b"Host: whcms.local",
        b"Upgrade: websocket",
        b"Connection: Upgrade",
        b"Sec-WebSocket-Key: " + base64.b64encode(os.urandom(16)),
        b"Sec-WebSocket-Version: 13",
    ]
    lines.extend(k + b": " + v for k, v in headers)
    blob = b"\r\n".join(lines)
    return blob + (b"\r\n\r\n" if final_crlf else b"\r\n")


def send_case(sock_path: Path, case: dict) -> dict:
    raw = b""
    err = ""
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(2.0)
            s.connect(str(sock_path))
            s.sendall(case["request"])
            raw += recv_some(s, case.get("read1", 0.35))
            if case.get("after"):
                s.sendall(case["after"])
                raw += recv_some(s, case.get("read2", 0.45))
    except Exception as exc:
        err = repr(exc)
    return {
        "label": case["label"],
        "request_len": len(case["request"]),
        "after_len": len(case.get("after", b"")),
        "error": err,
        "raw_len": len(raw),
        "has_101": b"101 Switching" in raw,
        "has_ready": b'"type":"ready"' in raw,
        "has_bad_request": b"bad request" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_auth_required": b"auth required" in raw,
        "has_process_ok": b'"type":"process","ok":true' in raw,
        "has_flag": b"NHNC{" in raw,
        "raw_prefix": raw[:600].decode("utf-8", "replace"),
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
        huge_key = base64.b64encode(b"K" * 4096)
        huge_proto = b"P" * 8192
        huge_path = b"/ws" + b"A" * 4096
        huge_host = b"H" * 8192
        huge_name = b"X-WhCMS-" + b"N" * 2048
        huge_value = b"V" * 8192
        process_json = b'{"type":"process","name":"lenfuzz"}'
        message_json = b'{"type":"message","text":"lenfuzz"}'
        long_process = b'{"type":"process","name":"' + b"A" * 70000 + b'"}'
        cases = [
            {"label": "control_process", "request": make_request(b"/ws", []), "after": ws_frame(process_json)},
            {"label": "oversized_sec_websocket_key", "request": make_request(b"/ws", [(b"Sec-WebSocket-Key", huge_key)]), "after": ws_frame(process_json)},
            {"label": "oversized_protocol", "request": make_request(b"/ws", [(b"Sec-WebSocket-Protocol", huge_proto)]), "after": ws_frame(process_json)},
            {"label": "oversized_path", "request": make_request(huge_path, []), "after": b""},
            {"label": "oversized_host", "request": make_request(b"/ws", [(b"Host", huge_host)]), "after": ws_frame(process_json)},
            {"label": "oversized_header_name", "request": make_request(b"/ws", [(huge_name, huge_value[:16])]), "after": ws_frame(process_json)},
            {"label": "oversized_header_value", "request": make_request(b"/ws", [(b"X-WhCMS-Fill", huge_value)]), "after": ws_frame(process_json)},
            {"label": "many_duplicate_headers", "request": make_request(b"/ws", [(b"X-Dup", str(i).encode()) for i in range(300)]), "after": ws_frame(process_json)},
            {"label": "nul_in_header_value", "request": make_request(b"/ws", [(b"X-Nul", b"AA\x00BB"), (b"Sec-WebSocket-Protocol", b"process")]), "after": ws_frame(process_json)},
            {"label": "incomplete_very_long_header", "request": make_request(b"/ws", [(b"X-Hang", b"Z" * 16000)], final_crlf=False), "after": b"", "read1": 0.6},
            {"label": "long_text_message_frame", "request": make_request(b"/ws", []), "after": ws_frame(b'{"type":"message","text":"' + b"M" * 70000 + b'"}'), "read2": 0.8},
            {"label": "long_process_frame", "request": make_request(b"/ws", []), "after": ws_frame(long_process), "read2": 0.8},
            {"label": "fragment_like_large_continuation", "request": make_request(b"/ws", []), "after": ws_frame(message_json, opcode=0x0), "read2": 0.5},
        ]
        for case in cases:
            before_alive = proc.poll() is None
            row = send_case(sock_path, case)
            time.sleep(0.05)
            row["parent_alive_after"] = proc.poll() is None
            row["parent_was_alive_before"] = before_alive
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

    stderr_text = (out / "inner.stderr").read_text(errors="replace") if (out / "inner.stderr").exists() else ""
    stdout_text = (out / "inner.stdout").read_text(errors="replace") if (out / "inner.stdout").exists() else ""
    interesting = [
        r for r in rows
        if r["has_flag"] or r["has_process_ok"] or not r["parent_alive_after"] or r["error"] or (
            not r["has_ready"] and not r["has_bad_request"] and not r["has_not_allowed"] and not r["has_auth_required"] and r["raw_len"] > 0
        )
    ]
    summary = {
        "case_count": len(rows),
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "process_ok_labels": [r["label"] for r in rows if r["has_process_ok"]],
        "parent_died_labels": [r["label"] for r in rows if not r["parent_alive_after"]],
        "error_labels": [r["label"] for r in rows if r["error"]],
        "interesting_labels": [r["label"] for r in interesting],
        "stderr_len": len(stderr_text),
        "stdout_len": len(stdout_text),
        "stderr_tail": stderr_text[-2000:],
        "rows": rows,
    }
    (out / "report.json").write_text(json.dumps({"rows": rows, "stdout": stdout_text[-4000:], "stderr": stderr_text[-4000:]}, indent=2) + "\n")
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
