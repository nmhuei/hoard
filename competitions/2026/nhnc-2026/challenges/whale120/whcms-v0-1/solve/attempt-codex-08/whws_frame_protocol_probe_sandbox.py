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
OUT = ATTEMPT / "whws_frame_protocol_probe_sandbox"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
PROCESS_NAME = "frameproto;printf FRAMEPROTO>&4;.png"


def chmod_tree(root: Path) -> None:
    for p in root.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def copy_runtime() -> None:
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
    chmod_tree(OUT)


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
    for _ in range(100):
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


def recv_frame(s: socket.socket, timeout=0.25):
    s.settimeout(timeout)
    try:
        h = recvn(s, 2)
    except (socket.timeout, EOFError, OSError):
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


def ws_frame(payload: bytes, opcode: int = 1, fin: bool = True, masked: bool = True, rsv: int = 0) -> bytes:
    first = (0x80 if fin else 0) | ((rsv & 0x7) << 4) | (opcode & 0x0F)
    mask = b"FP08" if masked else b""
    n = len(payload)
    if n < 126:
        hdr = bytes([first, (0x80 if masked else 0) | n])
    elif n < 65536:
        hdr = bytes([first, (0x80 if masked else 0) | 126]) + n.to_bytes(2, "big")
    else:
        hdr = bytes([first, (0x80 if masked else 0) | 127]) + n.to_bytes(8, "big")
    if not masked:
        return hdr + payload
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def handshake(s: socket.socket) -> str:
    s.sendall(
        b"GET /ws HTTP/1.1\r\nHost: local\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
        b"Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n"
    )
    raw = b""
    while b"\r\n\r\n" not in raw and len(raw) < 8192:
        raw += s.recv(4096)
    return raw.decode("utf-8", "replace")


def drain(s: socket.socket):
    out = []
    while True:
        try:
            r = recv_frame(s)
        except OSError:
            return out
        if r is None:
            return out
        out.append(r)


def run_case(label: str, frames: list[bytes]):
    events = []
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(str(SOCK))
    events.append({"kind": "handshake", "value": handshake(s)})
    first = drain(s)
    events.extend({"kind": "recv", **x} for x in first)
    for i, frame in enumerate(frames):
        events.append({"kind": "send", "index": i, "hex_prefix": frame[:80].hex()})
        try:
            s.sendall(frame)
        except OSError as exc:
            events.append({"kind": "send_error", "error": repr(exc)})
            break
        events.extend({"kind": "recv", **x} for x in drain(s))
    s.close()
    return {"label": label, "events": events}


def payloads(row):
    return [e.get("payload", "") for e in row["events"] if e.get("kind") == "recv"]


def main() -> None:
    copy_runtime()
    proc = None
    proc_msg = json.dumps({"type": "process", "name": PROCESS_NAME}, separators=(",", ":")).encode()
    auth_msg = b'{"type":"auth","token":""}'
    cases = {
        "baseline_masked_text_process": [ws_frame(proc_msg)],
        "unmasked_text_process": [ws_frame(proc_msg, masked=False)],
        "binary_opcode_process": [ws_frame(proc_msg, opcode=2)],
        "ping_opcode_process": [ws_frame(proc_msg, opcode=9)],
        "pong_opcode_process": [ws_frame(proc_msg, opcode=10)],
        "continuation_without_start": [ws_frame(proc_msg, opcode=0)],
        "fragmented_process_two_frames": [
            ws_frame(proc_msg[:14], opcode=1, fin=False),
            ws_frame(proc_msg[14:], opcode=0, fin=True),
        ],
        "fragmented_process_bytewise": [
            ws_frame(proc_msg[i : i + 1], opcode=(1 if i == 0 else 0), fin=(i == len(proc_msg) - 1))
            for i in range(len(proc_msg))
        ],
        "fragmented_auth_then_process": [
            ws_frame(auth_msg[:8], opcode=1, fin=False),
            ws_frame(auth_msg[8:], opcode=0, fin=True),
            ws_frame(proc_msg),
        ],
        "two_json_one_text": [ws_frame(auth_msg + proc_msg)],
        "two_json_newline_one_text": [ws_frame(auth_msg + b"\n" + proc_msg)],
        "rsv1_text_process": [ws_frame(proc_msg, rsv=1)],
        "close_then_process": [ws_frame(b"", opcode=8), ws_frame(proc_msg)],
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
    summary = {
        "case_count": len(results),
        "process_ok": [
            r["label"]
            for r in results
            if any('"process","ok":true' in p or "FRAMEPROTO" in p for p in payloads(r))
        ],
        "auth_ok": [r["label"] for r in results if any('"auth","ok":true' in p for p in payloads(r))],
        "recv_by_label": {r["label"]: payloads(r) for r in results},
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "results": results}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
