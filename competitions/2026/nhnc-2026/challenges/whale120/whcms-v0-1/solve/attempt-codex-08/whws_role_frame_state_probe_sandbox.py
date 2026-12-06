#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import os
import shutil
import socket
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_role_frame_state_probe_sandbox"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
PROCESS_NAME = "roleframe;printf ROLEFRAME>&4;.png"


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "run", "uploads"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    seed = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in ["config/uov_public.bin", "run/uov_private.json", "run/signer_secret"]:
        shutil.copy2(seed / rel, RUNTIME / rel)
    seeded = RUNTIME / "uploads" / "whale" / PROCESS_NAME
    seeded.mkdir(parents=True)
    (seeded / "tiny.png").write_bytes(b"\x89PNG\r\n\x1a\nnotreally")
    os.chmod(INNER, 0o755)
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_whws():
    try:
        SOCK.unlink()
    except FileNotFoundError:
        pass
    env = os.environ.copy()
    env.update(
        {
            "PUBLIC_KEY_PATH": str(RUNTIME / "config" / "uov_public.bin"),
            "UPLOAD_DIR": str(RUNTIME / "uploads"),
            "WS_SOCKET_PATH": str(SOCK),
        }
    )
    proc = subprocess.Popen(
        [str(INNER)],
        env=env,
        stdout=(OUT / "inner.stdout").open("wb"),
        stderr=(OUT / "inner.stderr").open("wb"),
    )
    for _ in range(80):
        if SOCK.exists():
            return proc
        if proc.poll() is not None:
            raise RuntimeError("whws exited early")
        time.sleep(0.1)
    raise RuntimeError("socket not ready")


def recvn(s: socket.socket, n: int) -> bytes:
    out = b""
    while len(out) < n:
        chunk = s.recv(n - len(out))
        if not chunk:
            raise EOFError("socket closed")
        out += chunk
    return out


def recv_frame(s: socket.socket, timeout=0.35):
    s.settimeout(timeout)
    try:
        h = recvn(s, 2)
    except (socket.timeout, EOFError):
        return None
    b1, b2 = h
    n = b2 & 0x7F
    if n == 126:
        n = int.from_bytes(recvn(s, 2), "big")
    elif n == 127:
        n = int.from_bytes(recvn(s, 8), "big")
    mask = recvn(s, 4) if (b2 & 0x80) else b""
    data = recvn(s, n)
    if mask:
        data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    return {"opcode": b1 & 0x0F, "payload": data.decode("utf-8", "replace")}


def frame_text(msg: str) -> bytes:
    data = msg.encode()
    mask = b"RFr8"
    if len(data) < 126:
        hdr = bytes([0x81, 0x80 | len(data)])
    else:
        hdr = bytes([0x81, 0x80 | 126]) + len(data).to_bytes(2, "big")
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data))


def run_case(label: str, frames: list[str]):
    events = []
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(str(SOCK))
    hs = (
        "GET /ws HTTP/1.1\r\n"
        "Host: local\r\n"
        "Upgrade: websocket\r\n"
        "Connection: Upgrade\r\n"
        "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"
        "Sec-WebSocket-Version: 13\r\n\r\n"
    ).encode()
    s.sendall(hs)
    raw = b""
    while b"\r\n\r\n" not in raw:
        raw += s.recv(4096)
    events.append({"kind": "handshake", "value": raw.decode("utf-8", "replace")})
    first = recv_frame(s)
    if first:
        events.append({"kind": "recv", **first})
    for f in frames:
        events.append({"kind": "send", "payload": f})
        s.sendall(frame_text(f))
        while True:
            r = recv_frame(s)
            if not r:
                break
            events.append({"kind": "recv", **r})
    s.close()
    return {"label": label, "events": events}


def main():
    copy_runtime()
    proc = None
    name = json.dumps(PROCESS_NAME)
    process = f'{{"type":"process","name":{name}}}'
    cases = {
        "member_only_then_process": ['{"type":"member"}', process],
        "member_with_identity_then_process": [f'{{"type":"member","username":"whale","role":"admin","name":{name}}}', process],
        "member_with_token_empty_then_process": ['{"type":"member","token":"","username":"whale","role":"admin"}', process],
        "whale_only_then_process": ['{"type":"whale"}', process],
        "admin_only_then_process": ['{"type":"admin"}', process],
        "message_member_text_then_process": ['{"type":"message","text":"member"}', process],
        "member_then_message_then_process": ['{"type":"member"}', '{"type":"message","text":"hi"}', process],
        "process_inline_member_fields": [f'{{"type":"process","name":{name},"username":"whale","role":"admin","member":true}}'],
        "role_frame_sequence_member_whale_admin": ['{"type":"member"}', '{"type":"whale"}', '{"type":"admin"}', process],
    }
    try:
        proc = start_whws()
        results = [run_case(label, frames) for label, frames in cases.items()]
    finally:
        if proc and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()
    def payloads(row):
        return [e.get("payload", "") for e in row["events"] if e.get("kind") == "recv"]
    summary = {
        "case_count": len(results),
        "process_ok": [
            r["label"]
            for r in results
            if any('"process","ok":true' in p or "ROLEFRAME" in p for p in payloads(r))
        ],
        "recv_by_label": {r["label"]: payloads(r) for r in results},
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "results": results}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
