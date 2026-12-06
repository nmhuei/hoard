#!/usr/bin/env python3
import base64
import http.client
import json
import os
from pathlib import Path
import shutil
import socket
import sqlite3
import struct
import subprocess
import time
from urllib.parse import quote, urlencode


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "websocket_handshake_valid_token_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-ws-handshake-valid"
WEB_PORT = 18135
KNOWN_READER_HASH = "c060a96bb165008e8cc72c309ab4359e3f3e2951d460250fe1c4e34c74bf998f"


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
    db = sqlite3.connect(RUNTIME / "data" / "whcms.sqlite")
    db.execute("update users set password_hash=? where username='reader'", (KNOWN_READER_HASH,))
    db.commit()
    db.close()
    seeded = RUNTIME / "uploads" / "whale" / "seed;printf HANDSHAKEOK>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(
        bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082")
    )
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def free_port(port):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = f"""
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/signer.stdout 2> /work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/inner.stdout 2> /work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/inner.stderr &
for i in $(seq 1 100); do [ -S /work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/sock/whws.sock ] && break; sleep 0.1; done
WS_SOCKET_PATH=/work/solve/attempt-codex-05/websocket_handshake_valid_token_probe/sock/whws.sock gosu whcms /app/bin/whcms-web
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
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(120):
        if proc.poll() is not None:
            raise RuntimeError("container exited before web ready")
        try:
            r = http_request("GET", "/")
            if r["status"] in (200, 302):
                return proc
        except Exception:
            pass
        time.sleep(0.25)
    raise RuntimeError("web not ready")


def http_request(method, path, headers=None, body=b""):
    conn = http.client.HTTPConnection("127.0.0.1", WEB_PORT, timeout=5)
    conn.request(method, path, body=body, headers=headers or {})
    resp = conn.getresponse()
    data = resp.read()
    conn.close()
    return {"status": resp.status, "headers": {k.lower(): v for k, v in resp.getheaders()}, "body": data.decode("utf-8", "replace")}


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


def ws_frame(payload):
    data = payload.encode()
    key = os.urandom(4)
    if len(data) < 126:
        hdr = b"\x81" + bytes([0x80 | len(data)])
    else:
        hdr = b"\x81" + bytes([0x80 | 126]) + struct.pack("!H", len(data))
    return hdr + key + bytes(b ^ key[i % 4] for i, b in enumerate(data))


def ws_recv(sock, timeout=1):
    sock.settimeout(timeout)
    try:
        h = sock.recv(2)
        if len(h) < 2:
            return None
        b1, b2 = h
        n = b2 & 0x7F
        if n == 126:
            n = struct.unpack("!H", sock.recv(2))[0]
        elif n == 127:
            n = struct.unpack("!Q", sock.recv(8))[0]
        mask = sock.recv(4) if (b2 & 0x80) else b""
        data = b""
        while len(data) < n:
            chunk = sock.recv(n - len(data))
            if not chunk:
                break
            data += chunk
        if mask:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        return {"opcode": b1, "payload": data.decode("utf-8", "replace")}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e)}


def ws_case(label, path="/ws", headers=None):
    sock = socket.create_connection(("127.0.0.1", WEB_PORT), timeout=5)
    key = base64.b64encode(os.urandom(16)).decode()
    lines = [
        f"GET {path} HTTP/1.1",
        f"Host: 127.0.0.1:{WEB_PORT}",
        "Upgrade: websocket",
        "Connection: Upgrade",
        f"Sec-WebSocket-Key: {key}",
        "Sec-WebSocket-Version: 13",
        "User-Agent: codex-local-ws-handshake-valid/1.0",
    ]
    for k, v in (headers or {}).items():
        lines.append(f"{k}: {v}")
    sock.sendall(("\r\n".join(lines) + "\r\n\r\n").encode())
    hs = b""
    while b"\r\n\r\n" not in hs and len(hs) < 8192:
        hs += sock.recv(1024)
    process = '{"type":"process","name":"seed;printf HANDSHAKEOK>&4;.png"}'
    rec = {"label": label, "path": path, "headers": headers or {}, "handshake": hs.decode("iso-8859-1", "replace"), "frames": []}
    rec["upgraded"] = rec["handshake"].splitlines()[0].endswith("101 Switching Protocols") if rec["handshake"].splitlines() else False
    if rec["upgraded"]:
        sock.sendall(ws_frame(process))
        rec["frames"].append({"send": process})
        for _ in range(3):
            fr = ws_recv(sock)
            rec["frames"].append({"recv": fr})
            if fr and ("HANDSHAKEOK" in fr.get("payload", "") or "process" in fr.get("payload", "") or fr.get("error") == "TimeoutError"):
                break
    sock.close()
    return rec


def main():
    if not free_port(WEB_PORT):
        raise SystemExit("chosen port in use")
    reset_runtime()
    proc = None
    result = {"cases": []}
    try:
        proc = start_container()
        reader_member = signer_token("reader", "member")
        reader_admin = signer_token("reader", "admin")
        whale_member = signer_token("whale", "member")
        whale_admin = signer_token("whale", "admin")
        login = http_request("GET", "/login?" + urlencode({"username": "reader", "password": "readerpw"}))
        sid = login["headers"].get("set-cookie", "").split(";", 1)[0]
        cases = [
            ("query_reader_member", f"/ws?token={quote(reader_member)}", {}),
            ("query_reader_admin", f"/ws?token={quote(reader_admin)}", {}),
            ("query_whale_member", f"/ws?token={quote(whale_member)}", {}),
            ("query_whale_admin", f"/ws?token={quote(whale_admin)}", {}),
            ("cookie_token_whale_admin", "/ws", {"Cookie": f"token={whale_admin}; username=reader; role=member"}),
            ("subprotocol_whale_admin", "/ws", {"Sec-WebSocket-Protocol": whale_admin}),
            ("authorization_whale_admin", "/ws", {"Authorization": f"Bearer {whale_admin}"}),
            ("reader_sid_only", "/ws", {"Cookie": sid}),
            ("reader_sid_plus_query_role", "/ws?username=whale&role=admin", {"Cookie": sid}),
        ]
        for label, path, headers in cases:
            result["cases"].append(ws_case(label, path, headers))
            (OUT / "partial.json").write_text(json.dumps(result, indent=2) + "\n")
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "case_count": len(result["cases"]),
        "process_ok": [
            c["label"] for c in result["cases"]
            if any("HANDSHAKEOK" in ((f.get("recv") or {}).get("payload", "")) or '"process","ok":true' in ((f.get("recv") or {}).get("payload", "")) for f in c["frames"])
        ],
        "not_allowed": [
            c["label"] for c in result["cases"]
            if any("not allowed" in ((f.get("recv") or {}).get("payload", "")) for f in c["frames"])
        ],
        "upgraded": [c["label"] for c in result["cases"] if c["upgraded"]],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
