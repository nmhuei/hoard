#!/usr/bin/env python3
import base64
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
OUT = ATT / "whws_fragmentation_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-whws-frag"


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
    seeded = RUNTIME / "uploads" / "whale" / "seed;printf FRAGOK>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(
        bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082")
    )
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-05/whws_fragmentation_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-05/whws_fragmentation_probe/signer.stdout 2> /work/solve/attempt-codex-05/whws_fragmentation_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-05/whws_fragmentation_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-05/whws_fragmentation_probe/inner.stdout 2> /work/solve/attempt-codex-05/whws_fragmentation_probe/inner.stderr &
sleep 120
""".strip()
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        IMAGE, "-lc", sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("container exited")
        if SOCK.exists():
            time.sleep(0.5)
            return proc
        time.sleep(0.2)
    raise RuntimeError("socket not ready")


def signer_token(username, role):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
    req = (
        b"POST /sign-token HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nContent-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode()
        + f"x-whcms-internal: {secret}\r\n".encode()
        + b"Connection: close\r\n\r\n" + body
    )
    sh = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    for _ in range(30):
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
        raw = got.stdout.decode("utf-8", "replace")
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            return json.loads(raw.partition("\r\n\r\n")[2])["token"]
        time.sleep(0.2)
    raise RuntimeError("signer no response")


def make_frame(payload, opcode=1, fin=True):
    data = payload.encode()
    key = os.urandom(4)
    first = (0x80 if fin else 0) | opcode
    if len(data) < 126:
        hdr = bytes([first, 0x80 | len(data)])
    else:
        hdr = bytes([first, 0x80 | 126]) + struct.pack("!H", len(data))
    return hdr + key + bytes(b ^ key[i % 4] for i, b in enumerate(data))


def split_message(payload, cut):
    return [make_frame(payload[:cut], opcode=1, fin=False), make_frame(payload[cut:], opcode=0, fin=True)]


def recv_frame(sock, timeout=1):
    sock.settimeout(timeout)
    try:
        h = sock.recv(2)
        if len(h) < 2:
            return None
        b1, b2 = h
        n = b2 & 0x7f
        if n == 126:
            n = struct.unpack("!H", sock.recv(2))[0]
        elif n == 127:
            n = struct.unpack("!Q", sock.recv(8))[0]
        mask = sock.recv(4) if b2 & 0x80 else b""
        data = b""
        while len(data) < n:
            data += sock.recv(n - len(data))
        if mask:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        return {"opcode": b1, "payload": data.decode("utf-8", "replace")}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e)}


def ws_exchange(label, frame_blobs):
    hex_path = OUT / f"frames_{label}.hex"
    hex_path.write_text("\n".join(blob.hex() for blob in frame_blobs) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_fragmentation_probe/sock/whws.sock "
        f"FRAMES_HEX=/work/solve/attempt-codex-05/whws_fragmentation_probe/{hex_path.name} "
        "perl /work/solve/attempt-codex-05/inner_ws_raw_frame_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh])
    rec = {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": [], "recv": []}
    for line in got.stdout.splitlines():
        try:
            ev = json.loads(line)
        except Exception:
            ev = {"kind": "raw", "value": line}
        rec["events"].append(ev)
        if ev.get("kind") == "recv":
            rec["recv"].append({"payload": ev.get("value", "")})
        if ev.get("kind") == "handshake":
            rec["handshake"] = ev.get("value", "")
    return rec


def main():
    reset_runtime()
    proc = None
    result = {"cases": []}
    try:
        proc = start_container()
        reader = signer_token("reader", "member")
        reader_admin = signer_token("reader", "admin")
        admin = signer_token("whale", "admin")
        auth_reader = json.dumps({"type": "auth", "token": reader}, separators=(",", ":"))
        auth_reader_admin = json.dumps({"type": "auth", "token": reader_admin}, separators=(",", ":"))
        auth_admin = json.dumps({"type": "auth", "token": admin}, separators=(",", ":"))
        process = '{"type":"process","name":"seed;printf FRAGOK>&4;.png"}'
        cases = {
            "unauth_process_fragmented": split_message(process, 12),
            "reader_auth_fragmented_then_process": split_message(auth_reader, 20) + [make_frame(process)],
            "reader_auth_then_process_fragmented": [make_frame(auth_reader)] + split_message(process, 18),
            "reader_admin_auth_then_process_fragmented": [make_frame(auth_reader_admin)] + split_message(process, 18),
            "admin_auth_fragmented_then_process_fragmented": split_message(auth_admin, 20) + split_message(process, 18),
            "auth_and_process_coalesced": [make_frame(auth_reader) + make_frame(process)],
        }
        for label, frames in cases.items():
            result["cases"].append(ws_exchange(label, frames))
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "case_count": len(result["cases"]),
        "auth_ok": [c["label"] for c in result["cases"] if any('"auth","ok":true' in (f or {}).get("payload", "") for f in c["recv"] if f)],
        "process_ok": [c["label"] for c in result["cases"] if any('"process","ok":true' in (f or {}).get("payload", "") or "FRAGOK" in (f or {}).get("payload", "") for f in c["recv"] if f)],
        "not_allowed": [c["label"] for c in result["cases"] if any("not allowed" in (f or {}).get("payload", "") for f in c["recv"] if f)],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
