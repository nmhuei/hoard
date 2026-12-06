#!/usr/bin/env python3
import base64
import http.client
import json
import os
from pathlib import Path
import shutil
import socket
import struct
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "web_wrapper_raw_frame_differential"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-web-raw-diff"
WEB_PORT = 18146


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def reset_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    src = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in [
        "data/whcms.sqlite",
        "data/admin-note.txt",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
        "run/signer_secret",
    ]:
        shutil.copy2(src / rel, RUNTIME / rel)
    seeded = RUNTIME / "uploads" / "whale" / "webraw;printf WEBRAW>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(
        bytes.fromhex(
            "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
            "0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"
        )
    )
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def http_get(path):
    conn = http.client.HTTPConnection("127.0.0.1", WEB_PORT, timeout=5)
    conn.request("GET", path)
    resp = conn.getresponse()
    data = resp.read()
    conn.close()
    return resp.status, data


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-06/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/signer.stdout 2> /work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/inner.stdout 2> /work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/inner.stderr &
for i in $(seq 1 100); do [ -S /work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/sock/whws.sock ] && break; sleep 0.1; done
WS_SOCKET_PATH=/work/solve/attempt-codex-06/web_wrapper_raw_frame_differential/sock/whws.sock gosu whcms /app/bin/whcms-web
""".strip()
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{WEB_PORT}:3000",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash", IMAGE, "-lc", sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(120):
        if proc.poll() is not None:
            raise RuntimeError("container exited before web ready")
        try:
            st, _ = http_get("/")
            if st in (200, 302):
                return proc
        except Exception:
            pass
        time.sleep(0.25)
    raise RuntimeError("web not ready")


def signer_token(username, role):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
    req = (
        b"POST /sign-token HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nContent-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode()
        + f"x-whcms-internal: {secret}\r\n".encode()
        + b"Connection: close\r\n\r\n"
        + body
    )
    sh = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    for _ in range(50):
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
        raw = got.stdout.decode("utf-8", "replace")
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            return json.loads(raw.partition("\r\n\r\n")[2])["token"]
        time.sleep(0.2)
    raise RuntimeError("signer did not respond")


def make_frame(payload: bytes, opcode=1, masked=True, rsv1=False):
    b1 = (0x80 | opcode | (0x40 if rsv1 else 0))
    n = len(payload)
    if n < 126:
        hdr = bytes([b1, (0x80 if masked else 0) | n])
    else:
        hdr = bytes([b1, (0x80 if masked else 0) | 126]) + struct.pack(">H", n)
    if not masked:
        return hdr + payload
    mask = b"WebR"
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def recv_frame(sock, timeout=0.8):
    sock.settimeout(timeout)
    try:
        h = sock.recv(2)
        if len(h) < 2:
            return None
        b1, b2 = h
        n = b2 & 0x7F
        if n == 126:
            n = struct.unpack(">H", sock.recv(2))[0]
        elif n == 127:
            n = struct.unpack(">Q", sock.recv(8))[0]
        mask = sock.recv(4) if (b2 & 0x80) else b""
        data = b""
        while len(data) < n:
            chunk = sock.recv(n - len(data))
            if not chunk:
                break
            data += chunk
        if mask:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        return {"opcode": b1 & 0x0F, "raw_b1": b1, "payload": data.decode("utf-8", "replace")}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e)}


def ws_raw_case(label, frames):
    s = socket.create_connection(("127.0.0.1", WEB_PORT), timeout=5)
    key = base64.b64encode(os.urandom(16)).decode()
    req = (
        f"GET /ws HTTP/1.1\r\nHost: 127.0.0.1:{WEB_PORT}\r\nUpgrade: websocket\r\n"
        f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
    ).encode()
    s.sendall(req)
    hs = b""
    while b"\r\n\r\n" not in hs and len(hs) < 8192:
        hs += s.recv(1024)
    rec = {"label": label, "handshake": hs.decode("iso-8859-1", "replace"), "events": []}
    for fr in frames:
        s.sendall(fr)
        got = []
        for _ in range(4):
            r = recv_frame(s)
            if not r:
                break
            got.append(r)
            if r.get("error") == "TimeoutError":
                break
        rec["events"].append({"sent_hex_prefix": fr[:24].hex(), "recv": got})
    s.close()
    return rec


def main():
    reset_runtime()
    proc = None
    result = {"cases": []}
    try:
        proc = start_container()
        member = signer_token("reader", "member")
        admin = signer_token("whale", "admin")
        pname = "webraw;printf WEBRAW>&4;.png"
        process = json.dumps({"type": "process", "name": pname}, separators=(",", ":")).encode()
        member_auth = json.dumps({"type": "auth", "token": member}, separators=(",", ":")).encode()
        admin_auth = json.dumps({"type": "auth", "token": admin}, separators=(",", ":")).encode()
        cases = {
            "web_baseline_unauth_process": [make_frame(process)],
            "web_member_auth_then_process": [make_frame(member_auth), make_frame(process)],
            "web_admin_auth_then_process": [make_frame(admin_auth), make_frame(process)],
            "web_unmasked_process": [make_frame(process, masked=False)],
            "web_rsv1_process": [make_frame(process, rsv1=True)],
            "web_member_auth_nul_process_same_frame": [make_frame(member_auth + b"\x00" + process), make_frame(process)],
            "web_admin_auth_then_unmasked_process": [make_frame(admin_auth), make_frame(process, masked=False)],
            "web_admin_auth_then_rsv1_process": [make_frame(admin_auth), make_frame(process, rsv1=True)],
        }
        for label, frames in cases.items():
            result["cases"].append(ws_raw_case(label, frames))
            (OUT / "partial.json").write_text(json.dumps(result, indent=2) + "\n")
        result["process_ok"] = [
            c["label"]
            for c in result["cases"]
            if any("WEBRAW" in r.get("payload", "") or '"process","ok":true' in r.get("payload", "") for e in c["events"] for r in e["recv"])
        ]
        result["recv_by_label"] = {
            c["label"]: [r.get("payload") or r.get("error") for e in c["events"] for r in e["recv"]]
            for c in result["cases"]
        }
        result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "case_count": len(result["cases"]),
        "process_ok": result.get("process_ok", []),
        "recv_by_label": result.get("recv_by_label", {}),
        "inner_stderr_tail": result.get("inner_stderr_tail", ""),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
