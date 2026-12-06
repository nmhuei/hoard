#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import os
import shutil
import signal
import socket
import struct
import subprocess
import time
from pathlib import Path


HOST_CHAL = Path(__file__).resolve().parents[2]
ATTEMPT_REL = Path("solve/attempt-codex-10")
OUT_REL = ATTEMPT_REL / "whws_dispatch_vocabulary_probe"
BOX = Path("/Users/jeromequeck/CTF/sandbox/box")
GHIDRA_REBASE = 0x100000
TYPE_TABLE_VA = 0x10D600


def run_outer() -> int:
    out = HOST_CHAL / OUT_REL
    out.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(BOX),
        str(HOST_CHAL),
        "python3",
        str(Path("/work") / ATTEMPT_REL / "whws_dispatch_vocabulary_probe.py"),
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


def va_to_offset(blob: bytes, va: int) -> int:
    if blob[:4] != b"\x7fELF" or blob[4] != 2 or blob[5] != 1:
        raise ValueError("expected little-endian ELF64")
    e_phoff = struct.unpack_from("<Q", blob, 0x20)[0]
    e_phentsize = struct.unpack_from("<H", blob, 0x36)[0]
    e_phnum = struct.unpack_from("<H", blob, 0x38)[0]
    candidates = [va]
    if va >= GHIDRA_REBASE:
        candidates.append(va - GHIDRA_REBASE)
    for candidate in candidates:
        for i in range(e_phnum):
            off = e_phoff + i * e_phentsize
            p_type = struct.unpack_from("<I", blob, off)[0]
            if p_type != 1:
                continue
            p_offset = struct.unpack_from("<Q", blob, off + 0x08)[0]
            p_vaddr = struct.unpack_from("<Q", blob, off + 0x10)[0]
            p_filesz = struct.unpack_from("<Q", blob, off + 0x20)[0]
            if p_vaddr <= candidate < p_vaddr + p_filesz:
                return p_offset + (candidate - p_vaddr)
    raise ValueError(f"VA 0x{va:x} not in loadable file range")


def cstring_at(blob: bytes, va: int, max_len: int = 256) -> str:
    off = va_to_offset(blob, va)
    end = blob.find(b"\x00", off, off + max_len)
    if end < 0:
        end = off + max_len
    return blob[off:end].decode("latin1", "replace")


def decode_type_table(blob: bytes) -> list[dict]:
    off = va_to_offset(blob, TYPE_TABLE_VA)
    rows: list[dict] = []
    pos = off
    for idx in range(64):
        code = blob[pos]
        if code == 0:
            break
        ln = blob[pos + 1]
        key = blob[pos + 2]
        enc = blob[pos + 3 : pos + 3 + ln]
        dec = bytes(b ^ key for b in enc)
        try:
            text = dec.decode("ascii")
        except UnicodeDecodeError:
            text = dec.decode("latin1", "replace")
        rows.append(
            {
                "index": idx,
                "code": code,
                "length": ln,
                "xor_key": key,
                "encoded_hex": enc.hex(),
                "decoded": text,
                "entry_va": TYPE_TABLE_VA + (pos - off),
            }
        )
        pos += 3 + ln
    return rows


def ws_frame(payload: bytes, opcode: int = 0x1) -> bytes:
    mask = b"VOCB"
    n = len(payload)
    head = bytes([0x80 | opcode])
    if n < 126:
        head += bytes([0x80 | n])
    elif n < 65536:
        head += bytes([0x80 | 126]) + n.to_bytes(2, "big")
    else:
        head += bytes([0x80 | 127]) + n.to_bytes(8, "big")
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


def recv_some(sock: socket.socket, seconds: float = 0.6) -> bytes:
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


def send_case(sock_path: Path, payloads: list[bytes]) -> dict:
    raw = b""
    error = ""
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(3.0)
            s.connect(str(sock_path))
            s.sendall(handshake())
            raw += recv_some(s, 0.25)
            for payload in payloads:
                s.sendall(ws_frame(payload))
                raw += recv_some(s, 0.45)
    except Exception as exc:
        error = repr(exc)
    text = raw.decode("utf-8", "replace")
    return {
        "payloads": [p.decode("utf-8", "replace") for p in payloads],
        "error": error,
        "raw_len": len(raw),
        "response_prefix": text[:1400],
        "has_ready": b'"type":"ready"' in raw,
        "has_bad_request": b"bad request" in raw,
        "has_auth_required": b"auth required" in raw,
        "has_empty_message": b"empty message" in raw,
        "has_auth_false": b'"type":"auth","ok":false' in raw,
        "has_auth_true": b'"type":"auth","ok":true' in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_message": b'"type":"message"' in raw,
        "has_process_false": b'"type":"process","ok":false' in raw,
        "has_process_true": b'"type":"process","ok":true' in raw,
        "has_flag": b"NHNC{" in raw or b"flag{" in raw,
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

    inner_src = root / "solve/attempt-codex-03/whws_inner/whws_inner.elf"
    pub_src = root / "solve/attempt-codex-03/docker_runtime_samples/run-0/config/uov_public.bin"
    inner = out / "whws_inner_copy.elf"
    shutil.copy2(inner_src, inner)
    inner.chmod(0o755)
    shutil.copy2(pub_src, out / "runtime/config/uov_public.bin")

    blob = inner.read_bytes()
    type_rows = decode_type_table(blob)
    string_constants = {
        "json_key_format_at_0x10d301": cstring_at(blob, 0x10D301),
        "token_field_format_at_0x10d346": cstring_at(blob, 0x10D346),
        "json_key_type_at_0x10d366": cstring_at(blob, 0x10D366),
        "token_role_at_0x10d37e": cstring_at(blob, 0x10D37E),
        "token_exp_at_0x10d383": cstring_at(blob, 0x10D383),
        "json_key_text_at_0x10d3d7": cstring_at(blob, 0x10D3D7),
    }
    (out / "decoded_type_table.json").write_text(json.dumps(type_rows, indent=2) + "\n")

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
        seen: set[str] = set()
        candidates = [r["decoded"] for r in type_rows]
        candidates += [
            "auth",
            "message",
            "process",
            "snapshot",
            "ping",
            "read",
            "debug",
            "flag",
            "admin",
            "whale",
            "reader",
            "convert",
            "upload",
        ]
        for typ in candidates:
            if typ in seen:
                continue
            seen.add(typ)
            payload = json.dumps(
                {
                    "type": typ,
                    "token": "bad.bad",
                    "text": f"codex10-{typ}",
                    "name": f"codex10-{typ}",
                    "folder": f"codex10-{typ}",
                },
                separators=(",", ":"),
            ).encode()
            row = send_case(sock_path, [payload])
            row["label"] = f"type:{typ}"
            row["type"] = typ
            row["parent_alive_after"] = proc.poll() is None
            rows.append(row)
            if proc.poll() is not None:
                break

        combo_cases = [
            (
                "unauth_two_step_message_then_process",
                [
                    b'{"type":"message","text":"codex10"}',
                    b'{"type":"process","name":"codex10"}',
                ],
            ),
            (
                "unauth_empty_type_then_process",
                [b'{"type":"","text":"codex10"}', b'{"type":"process","name":"codex10"}'],
            ),
            (
                "unauth_numeric_type_values",
                [
                    b'{"type":"1","token":"bad.bad"}',
                    b'{"type":"2","text":"codex10"}',
                    b'{"type":"4","name":"codex10"}',
                ],
            ),
        ]
        for label, payloads in combo_cases:
            row = send_case(sock_path, payloads)
            row["label"] = label
            row["type"] = None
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
        "decoded_types": [{"code": r["code"], "decoded": r["decoded"]} for r in type_rows],
        "string_constants": string_constants,
        "case_count": len(rows),
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "auth_true_labels": [r["label"] for r in rows if r["has_auth_true"]],
        "process_true_labels": [r["label"] for r in rows if r["has_process_true"]],
        "message_labels": [r["label"] for r in rows if r["has_message"]],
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--inside", action="store_true")
    args = parser.parse_args()
    return run_inside() if args.inside else run_outer()


if __name__ == "__main__":
    raise SystemExit(main())
