#!/usr/bin/env python3
from __future__ import annotations

import base64
import importlib.util
import json
import os
import socket
import time
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "ws_frame_semantics_probe"
BASE_PATH = ATTEMPT / "raw_upgrade_proxy_probe.py"
LOCAL_FLAG = "NHNC{WS_FRAME_SEMANTICS_LOCAL_FLAG}"


def load_base():
    spec = importlib.util.spec_from_file_location("raw_upgrade_proxy_probe_base2", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load base harness")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.OUT = OUT
    mod.RUNTIME = OUT / "runtime"
    mod.SOCK = OUT / "sock" / "whws.sock"
    mod.NAME = "whcms-codex09-ws-frame-semantics"
    return mod


def frame(payload: bytes, opcode: int = 1, fin: bool = True, masked: bool = True, rsv: int = 0) -> bytes:
    first = (0x80 if fin else 0) | ((rsv & 7) << 4) | (opcode & 0x0F)
    n = len(payload)
    if n < 126:
        hdr = bytes([first, (0x80 if masked else 0) | n])
    elif n < 65536:
        hdr = bytes([first, (0x80 if masked else 0) | 126]) + n.to_bytes(2, "big")
    else:
        hdr = bytes([first, (0x80 if masked else 0) | 127]) + n.to_bytes(8, "big")
    if not masked:
        return hdr + payload
    mask = b"Z9z!"
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def read_available(sock: socket.socket, seconds: float = 0.8) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks = []
    while time.time() < deadline:
        try:
            b = sock.recv(8192)
            if not b:
                break
            chunks.append(b)
        except BlockingIOError:
            time.sleep(0.03)
        except OSError:
            break
    sock.setblocking(True)
    return b"".join(chunks)


def send_case(port: int, payloads: list[bytes], label: str) -> dict:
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
        with socket.create_connection(("127.0.0.1", port), timeout=4.0) as sock:
            sock.sendall(req)
            raw = read_available(sock, 0.35)
            for payload in payloads:
                sock.sendall(payload)
                raw += read_available(sock, 0.45)
    except OSError as exc:
        err = repr(exc)
    text = raw[:2048].decode("utf-8", "replace")
    return {
        "label": label,
        "sent_lengths": [len(x) for x in payloads],
        "error": err,
        "raw_len": len(raw),
        "raw_text_prefix": text,
        "raw_hex_prefix": raw[:700].hex(),
        "has_ready": b'"type":"ready"' in raw or b'"type": "ready"' in raw,
        "has_auth_required": b"auth required" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_unknown_type": b"unknown type" in raw,
        "has_process_ok": b'"type":"process","ok":true' in raw or b'"type": "process", "ok": true' in raw,
        "has_flag": b"NHNC{" in raw or LOCAL_FLAG.encode() in raw,
    }


def main() -> int:
    base = load_base()
    base.prepare()
    port = base.free_port()
    proc = base.start_stack(port)
    nonce = f"codex09frame{int(time.time())}"
    msg = json.dumps({"type": "message", "text": nonce}, separators=(",", ":")).encode()
    proc_json = json.dumps({"type": "process", "name": nonce, "folder": nonce}, separators=(",", ":")).encode()
    authish = json.dumps({"type": "auth", "token": "bad"}, separators=(",", ":")).encode()
    cases = [
        ("control text message", [frame(msg)]),
        ("control text process", [frame(proc_json)]),
        ("binary process opcode2", [frame(proc_json, opcode=2)]),
        ("binary message opcode2", [frame(msg, opcode=2)]),
        ("fragmented process text-cont", [frame(proc_json[:10], opcode=1, fin=False), frame(proc_json[10:], opcode=0, fin=True)]),
        ("fragmented message text-cont", [frame(msg[:8], opcode=1, fin=False), frame(msg[8:], opcode=0, fin=True)]),
        ("continuation only process", [frame(proc_json, opcode=0, fin=True)]),
        ("ping process payload", [frame(proc_json[:40], opcode=9, fin=True)]),
        ("pong process payload", [frame(proc_json[:40], opcode=10, fin=True)]),
        ("close process payload", [frame(proc_json[:40], opcode=8, fin=True)]),
        ("rsv1 text process", [frame(proc_json, opcode=1, fin=True, rsv=1)]),
        ("rsv7 text process", [frame(proc_json, opcode=1, fin=True, rsv=7)]),
        ("unmasked text process", [frame(proc_json, opcode=1, fin=True, masked=False)]),
        ("zero text then process", [frame(b"", opcode=1), frame(proc_json)]),
        ("auth bad then continuation process", [frame(authish), frame(proc_json[:12], opcode=1, fin=False), frame(proc_json[12:], opcode=0, fin=True)]),
        ("message fragmented then process", [frame(msg[:8], opcode=1, fin=False), frame(msg[8:], opcode=0, fin=True), frame(proc_json)]),
    ]
    rows = []
    try:
        base.wait_ready(proc, port)
        rows = [send_case(port, payloads, label) for label, payloads in cases]
    finally:
        base.run(["docker", "rm", "-f", base.NAME], timeout=20)
        try:
            proc.wait(timeout=10)
        except Exception:
            proc.kill()
    interesting = [
        r for r in rows
        if r["has_process_ok"] or r["has_flag"] or not (r["has_not_allowed"] or r["has_auth_required"] or r["has_ready"])
    ]
    summary = {
        "nonce": nonce,
        "case_count": len(rows),
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "process_ok_labels": [r["label"] for r in rows if r["has_process_ok"]],
        "not_allowed_labels": [r["label"] for r in rows if r["has_not_allowed"]],
        "auth_required_labels": [r["label"] for r in rows if r["has_auth_required"]],
        "unknown_type_labels": [r["label"] for r in rows if r["has_unknown_type"]],
        "interesting": [
            {k: r[k] for k in ["label", "error", "raw_len", "raw_text_prefix", "has_ready", "has_auth_required", "has_not_allowed", "has_unknown_type", "has_process_ok", "has_flag"]}
            for r in interesting
        ],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
