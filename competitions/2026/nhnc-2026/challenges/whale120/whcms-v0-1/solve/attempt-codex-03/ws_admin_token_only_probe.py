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


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "ws_admin_token_only_probe"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex03-ws-token-only"
HTTP_PORT = 18084
SIGNER_PORT = 19100


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    src = ATTEMPT / "docker_runtime_samples" / "run-0"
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
    # Seed one upload-looking entry so token-only process can be separated from token-only placement.
    seeded = RUNTIME / "uploads" / "whale" / "seed;printf WSSEEDED>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(b"\x89PNG\r\n\x1a\nnotreally")
    for p in RUNTIME.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except Exception:
            pass


def tree():
    base = RUNTIME / "uploads"
    if not base.exists():
        return []
    return sorted(str(p.relative_to(base)) for p in base.rglob("*"))


def start_container():
    run(["docker", "rm", "-f", NAME])
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{HTTP_PORT}:3000",
        "-p", f"127.0.0.1:{SIGNER_PORT}:9100",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc",
        (
            "set -u; "
            "gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-03/ws_admin_token_only_probe/signer.stdout 2> /work/solve/attempt-codex-03/ws_admin_token_only_probe/signer.stderr & "
            "gosu whcms /app/bin/whcms-web > /work/solve/attempt-codex-03/ws_admin_token_only_probe/web.stdout 2> /work/solve/attempt-codex-03/ws_admin_token_only_probe/web.stderr & "
            "(gosu whcms /app/bin/whws > /work/solve/attempt-codex-03/ws_admin_token_only_probe/whws.stdout 2> /work/solve/attempt-codex-03/ws_admin_token_only_probe/whws.stderr; echo $? > /work/solve/attempt-codex-03/ws_admin_token_only_probe/whws.exit) & "
            "sleep 300"
        ),
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(80):
        if proc.poll() is not None:
            break
        try:
            conn = http.client.HTTPConnection("127.0.0.1", HTTP_PORT, timeout=0.3)
            conn.request("GET", "/")
            res = conn.getresponse()
            res.read()
            conn.close()
            if res.status == 200:
                return proc, cmd
        except Exception:
            pass
        time.sleep(0.25)
    logs = run(["docker", "logs", NAME])
    (OUT / "docker.logs").write_text(logs.stdout + logs.stderr)
    raise RuntimeError(f"container not ready rc={proc.poll()}")


def signer_token(username, role):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
    req = (
        b"POST /sign-token HTTP/1.1\r\n"
        b"Host: 127.0.0.1:9100\r\n"
        b"Content-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode()
        + f"x-whcms-internal: {secret}\r\n".encode()
        + b"Connection: close\r\n\r\n"
        + body
    )
    script = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    last = None
    for _ in range(20):
        got = subprocess.run(
            ["docker", "exec", "-i", NAME, "/bin/bash", "-lc", script],
            input=req,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=5,
        )
        raw = got.stdout.decode("utf-8", "replace")
        last = {"returncode": got.returncode, "stdout": raw, "stderr": got.stderr.decode("utf-8", "replace")}
        if "\r\n\r\n" in raw or "\n\n" in raw:
            head, _, resp_body = raw.partition("\r\n\r\n")
            if not resp_body:
                head, _, resp_body = raw.partition("\n\n")
            status = int(head.split()[1])
            return {"status": status, "raw_head": head, "body": resp_body, "exec": last}
        time.sleep(0.2)
    return {"status": None, "body": "", "exec": last}


def ws_frame(payload):
    raw = payload.encode()
    key = os.urandom(4)
    if len(raw) < 126:
        hdr = bytes([0x81, 0x80 | len(raw)])
    else:
        hdr = bytes([0x81, 0x80 | 126]) + struct.pack("!H", len(raw))
    return hdr + key + bytes(b ^ key[i % 4] for i, b in enumerate(raw))


def recv_frame(sock, timeout=2.0):
    sock.settimeout(timeout)
    try:
        h = sock.recv(2)
        if len(h) < 2:
            return None
        b1, b2 = h
        length = b2 & 0x7F
        if length == 126:
            length = struct.unpack("!H", sock.recv(2))[0]
        elif length == 127:
            length = struct.unpack("!Q", sock.recv(8))[0]
        mask = sock.recv(4) if b2 & 0x80 else b""
        data = b""
        while len(data) < length:
            chunk = sock.recv(length - len(data))
            if not chunk:
                break
            data += chunk
        if mask:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        return {"opcode": b1 & 0x0F, "payload": data.decode("utf-8", "replace"), "raw_hex": data.hex()[:256]}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e)}


def ws_sequence(label, frames):
    try:
        sock = socket.create_connection(("127.0.0.1", HTTP_PORT), timeout=5)
    except Exception as e:
        return {"label": label, "connect_error": type(e).__name__, "message": str(e)}
    key = base64.b64encode(os.urandom(16)).decode()
    req = (
        "GET /ws HTTP/1.1\r\n"
        f"Host: 127.0.0.1:{HTTP_PORT}\r\n"
        "Upgrade: websocket\r\n"
        "Connection: Upgrade\r\n"
        f"Sec-WebSocket-Key: {key}\r\n"
        "Sec-WebSocket-Version: 13\r\n\r\n"
    )
    sock.sendall(req.encode())
    hs = b""
    try:
        while b"\r\n\r\n" not in hs:
            chunk = sock.recv(1024)
            if not chunk:
                break
            hs += chunk
    except Exception as e:
        sock.close()
        return {"label": label, "handshake_error": type(e).__name__, "message": str(e), "partial": hs.decode("iso-8859-1", "replace")}
    out = [{"handshake": hs.decode("iso-8859-1", "replace")}]
    first = recv_frame(sock, 1.0)
    if first:
        out.append({"recv": first})
    for frame in frames:
        payload = json.dumps(frame, separators=(",", ":"))
        sock.sendall(ws_frame(payload))
        got = []
        for _ in range(3):
            r = recv_frame(sock, 1.0)
            if not r or r.get("error") == "TimeoutError":
                break
            got.append(r)
        out.append({"send": frame, "recv": got})
    sock.close()
    return {"label": label, "events": out}


def main():
    copy_runtime()
    before = tree()
    result = {"before_tree": before}
    proc = None
    try:
        proc, cmd = start_container()
        result["docker_cmd"] = cmd
        admin_resp = signer_token("whale", "admin")
        member_resp = signer_token("reader", "member")
        result["signer"] = {"admin": admin_resp, "member": member_resp}
        admin_token = json.loads(admin_resp["body"]).get("token", "")
        member_token = json.loads(member_resp["body"]).get("token", "")
        inj = "seed;printf WSSEEDED>&4;.png"
        fresh = "wsupload;printf WSUPLOAD>&4;.png"
        tiny = base64.b64encode(b"\x89PNG\r\n\x1a\nprobe").decode()
        result["ws"] = [
            ws_sequence("admin_auth_then_process_seeded", [
                {"type": "auth", "token": admin_token},
                {"type": "process", "name": inj},
            ]),
            ws_sequence("member_auth_then_process_seeded", [
                {"type": "auth", "token": member_token},
                {"type": "process", "name": inj},
            ]),
            ws_sequence("admin_upload_like_then_process_fresh", [
                {"type": "auth", "token": admin_token},
                {"type": "upload", "name": fresh, "folder": fresh, "filename": "tiny.png", "data": tiny},
                {"type": "file", "name": fresh, "filename": "tiny.png", "data": tiny},
                {"type": "media", "name": fresh, "filename": "tiny.png", "data": tiny},
                {"type": "process", "name": fresh},
            ]),
            ws_sequence("admin_process_no_auth_header_sid", [
                {"type": "process", "name": inj},
            ]),
        ]
        time.sleep(1)
        result["after_tree"] = tree()
        logs = run(["docker", "logs", NAME])
        result["docker_logs_tail"] = (logs.stdout + logs.stderr)[-8000:]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "admin_sign_status": result.get("signer", {}).get("admin", {}).get("status"),
        "member_sign_status": result.get("signer", {}).get("member", {}).get("status"),
        "before_tree": result.get("before_tree"),
        "after_tree": result.get("after_tree"),
        "ws_labels": [x["label"] for x in result.get("ws", [])],
        "docker_logs_tail": result.get("docker_logs_tail", "")[-1000:],
    }, indent=2))


if __name__ == "__main__":
    main()
