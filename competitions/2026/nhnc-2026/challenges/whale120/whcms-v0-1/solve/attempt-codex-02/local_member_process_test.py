#!/usr/bin/env python3
import base64
import hashlib
import json
import os
import re
import shutil
import socket
import sqlite3
import struct
import subprocess
import time
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = ROOT / "solve" / "attempt-codex-02"
BASE_SAMPLE = ATTEMPT / "work" / "docker-init-samples" / "run-0"
WORK = ATTEMPT / "work" / "member-process-test"
IMAGE = "whcms-codex02-init:latest"
NAME = "whcms-codex02-member-test"
PORT = 18082


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def prep_runtime():
    if WORK.exists():
        shutil.rmtree(WORK)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        shutil.copytree(BASE_SAMPLE / sub, WORK / sub)
    con = sqlite3.connect(WORK / "data" / "whcms.sqlite")
    con.execute("update users set password_hash=? where username='reader'", (hashlib.sha256(b"readerpw").hexdigest(),))
    con.commit()
    con.close()
    for p in WORK.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except Exception:
            pass


def start_container():
    run(["docker", "rm", "-f", NAME])
    cmd = [
        "docker", "run", "--name", NAME, "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{PORT}:3000",
        "-v", f"{WORK / 'data'}:/app/data",
        "-v", f"{WORK / 'config'}:/app/config",
        "-v", f"{WORK / 'logs'}:/app/logs",
        "-v", f"{WORK / 'uploads'}:/app/uploads",
        "-v", f"{WORK / 'run'}:/run/whcms",
        IMAGE,
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for _ in range(80):
        if proc.poll() is not None:
            out, err = proc.communicate(timeout=2)
            raise RuntimeError(f"container exited early rc={proc.returncode}\nstdout={out[-2000:]}\nstderr={err[-4000:]}")
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{PORT}/", timeout=0.25).read()
            return proc
        except Exception:
            time.sleep(0.25)
    out, err = proc.communicate(timeout=2) if proc.poll() is not None else ("", "")
    raise RuntimeError(f"container did not become ready rc={proc.poll()}\nstdout={out[-2000:]}\nstderr={err[-4000:]}")


def http_get(opener, path):
    with opener.open(f"http://127.0.0.1:{PORT}{path}", timeout=5) as r:
        raw = r.read()
        return r.status, r.geturl(), dict(r.headers.items()), raw.decode("utf-8", "replace")


def multipart(fields, files):
    boundary = "----codex" + os.urandom(8).hex()
    chunks = []
    for name, value in fields.items():
        chunks.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{value}\r\n".encode())
    for name, (filename, content, ctype) in files.items():
        chunks.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"; filename=\"{filename}\"\r\nContent-Type: {ctype}\r\n\r\n".encode() + content + b"\r\n")
    chunks.append(f"--{boundary}--\r\n".encode())
    return boundary, b"".join(chunks)


def upload(opener, folder):
    boundary, body = multipart({"folder": folder}, {"file": ("tiny.png", b"\x89PNG\r\n\x1a\nprobe", "image/png")})
    req = urllib.request.Request(
        f"http://127.0.0.1:{PORT}/upload",
        data=body,
        method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with opener.open(req, timeout=10) as r:
        raw = r.read()
        return r.status, r.geturl(), dict(r.headers.items()), raw.decode("utf-8", "replace")


def ws_frame(payload):
    data = payload.encode()
    key = os.urandom(4)
    hdr = b"\x81"
    if len(data) < 126:
        hdr += bytes([0x80 | len(data)])
    else:
        hdr += bytes([0x80 | 126]) + struct.pack("!H", len(data))
    return hdr + key + bytes(b ^ key[i % 4] for i, b in enumerate(data))


def recv_frame(sock, timeout=3):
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
            data += sock.recv(length - len(data))
        if mask:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        return {"opcode": b1, "payload": data.decode("utf-8", "replace")}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e)}


def ws_exchange(token, process_name):
    sock = socket.create_connection(("127.0.0.1", PORT), timeout=5)
    key = base64.b64encode(os.urandom(16)).decode()
    req = (
        "GET /ws HTTP/1.1\r\n"
        f"Host: 127.0.0.1:{PORT}\r\n"
        "Upgrade: websocket\r\n"
        "Connection: Upgrade\r\n"
        f"Sec-WebSocket-Key: {key}\r\n"
        "Sec-WebSocket-Version: 13\r\n\r\n"
    )
    sock.sendall(req.encode())
    hs = b""
    while b"\r\n\r\n" not in hs:
        hs += sock.recv(1024)
    frames = [{"handshake": hs.decode("iso-8859-1", "replace")}]
    for msg in [{"type": "auth", "token": token}, {"type": "process", "name": process_name}]:
        wire = json.dumps(msg, separators=(",", ":"))
        sock.sendall(ws_frame(wire))
        frames.append({"send": wire, "recv": recv_frame(sock)})
    sock.close()
    return frames


def main():
    prep_runtime()
    proc = start_container()
    result = {}
    try:
        cj = CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj), urllib.request.HTTPRedirectHandler())
        status, final_url, headers, body = http_get(opener, "/login?username=reader&password=readerpw")
        result["login"] = {"status": status, "final_url": final_url, "headers": headers, "body_preview": body[:500], "cookies": [c.name + "=" + c.value for c in cj]}
        status, final_url, headers, dashboard = http_get(opener, "/dashboard")
        token_match = re.search(r"[A-Za-z0-9_-]{20,}\.[0-9a-f]{80}", dashboard)
        token = token_match.group(0) if token_match else ""
        result["dashboard"] = {"status": status, "final_url": final_url, "token": token, "body_preview": dashboard[:1200]}
        folder = "memberx;id>&4;.png"
        try:
            up = upload(opener, folder)
            result["upload"] = {"status": up[0], "final_url": up[1], "headers": up[2], "body_preview": up[3][:800]}
        except Exception as e:
            result["upload_error"] = repr(e)
        result["uploads_tree"] = [str(p.relative_to(WORK / "uploads")) for p in (WORK / "uploads").rglob("*")]
        result["ws"] = ws_exchange(token, folder) if token else "no token"
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc.poll() is None:
            proc.kill()
    out = ATTEMPT / "local_member_process_test.json"
    out.write_text(json.dumps(result, indent=2, sort_keys=True))
    print(json.dumps(result, indent=2, sort_keys=True)[:5000])


if __name__ == "__main__":
    main()
