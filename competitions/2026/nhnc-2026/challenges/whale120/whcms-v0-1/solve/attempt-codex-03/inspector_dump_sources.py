#!/usr/bin/env python3
import base64
import hashlib
import json
import os
import shutil
import socket
import struct
import subprocess
import time
import urllib.request
from pathlib import Path


ROOT = Path.cwd()
ATTEMPT = ROOT / "solve" / "attempt-codex-03"
OUT = ATTEMPT / "inspector_sources"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
CONTAINER = "whcms-codex03-inspector"
PORT = 9229


class WS:
    def __init__(self, url: str):
        assert url.startswith("ws://")
        host_port_path = url[5:]
        host_port, self.path = host_port_path.split("/", 1)
        self.path = "/" + self.path
        if ":" in host_port:
            self.host, port = host_port.split(":", 1)
            self.port = int(port)
        else:
            self.host, self.port = host_port, 80
        self.sock = socket.create_connection((self.host, self.port), timeout=10)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET {self.path} HTTP/1.1\r\n"
            f"Host: {self.host}:{self.port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        resp = self.sock.recv(4096)
        if b" 101 " not in resp:
            raise RuntimeError(f"websocket handshake failed: {resp[:200]!r}")
        self.next_id = 1

    def send_json(self, obj: dict) -> None:
        data = json.dumps(obj).encode()
        header = bytearray([0x81])
        n = len(data)
        if n < 126:
            header.append(0x80 | n)
        elif n < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", n))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", n))
        mask = os.urandom(4)
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        self.sock.sendall(header + masked)

    def recv_json(self, timeout: float = 10.0) -> dict:
        self.sock.settimeout(timeout)
        b1 = self.sock.recv(1)
        if not b1:
            raise EOFError
        b2 = self.sock.recv(1)[0]
        opcode = b1[0] & 0x0F
        length = b2 & 0x7F
        if length == 126:
            length = struct.unpack("!H", self.sock.recv(2))[0]
        elif length == 127:
            length = struct.unpack("!Q", self.sock.recv(8))[0]
        if b2 & 0x80:
            mask = self.sock.recv(4)
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(self.sock.recv(length)))
        else:
            chunks = []
            remain = length
            while remain:
                chunk = self.sock.recv(remain)
                chunks.append(chunk)
                remain -= len(chunk)
            data = b"".join(chunks)
        if opcode == 8:
            raise EOFError
        return json.loads(data.decode())

    def call(self, method: str, params=None, timeout: float = 10.0) -> dict:
        msg_id = self.next_id
        self.next_id += 1
        self.send_json({"id": msg_id, "method": method, "params": params or {}})
        while True:
            msg = self.recv_json(timeout)
            if msg.get("id") == msg_id:
                return msg
            yield_event(msg)


events = []
scripts = {}


def yield_event(msg: dict) -> None:
    events.append(msg)
    if msg.get("method") == "Debugger.scriptParsed":
        p = msg.get("params", {})
        scripts[p.get("scriptId")] = p


def wait_http(url: str, timeout: float = 20.0) -> bytes:
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2) as r:
                return r.read()
        except Exception as e:
            last = e
            time.sleep(0.4)
    raise RuntimeError(f"timeout waiting for {url}: {last}")


def prep_runtime() -> None:
    if RUNTIME.exists():
        shutil.rmtree(RUNTIME)
    for d in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / d).mkdir(parents=True, exist_ok=True)
    sample = ATTEMPT / "docker_runtime_samples/run-0"
    for src, dst in [
        (sample / "data/whcms.sqlite", RUNTIME / "data/whcms.sqlite"),
        (sample / "data/admin-note.txt", RUNTIME / "data/admin-note.txt"),
        (sample / "config/uov_meta.json", RUNTIME / "config/uov_meta.json"),
        (sample / "config/uov_public.bin", RUNTIME / "config/uov_public.bin"),
        (sample / "run/uov_private.json", RUNTIME / "run/uov_private.json"),
        (sample / "run/signer_secret", RUNTIME / "run/signer_secret"),
    ]:
        shutil.copy2(src, dst)


def docker_start() -> subprocess.Popen:
    subprocess.run(["python3", str(ATTEMPT / "patch_web_inspector.py")], check=True, stdout=(OUT / "patch_web_inspector.out").open("wb"))
    subprocess.run(["docker", "rm", "-f", CONTAINER], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    cmd = [
        "docker", "run", "--name", CONTAINER, "--rm", "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{PORT}:{PORT}",
        "-p", "127.0.0.1:18081:3000",
        "-v", f"{ROOT}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc", "set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms; gosu whcms /work/solve/attempt-codex-03/whcms-web-inspector",
    ]
    return subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    prep_runtime()
    proc = docker_start()
    try:
        wait_http(f"http://127.0.0.1:{PORT}/json/list", 20)
        targets = json.loads(wait_http(f"http://127.0.0.1:{PORT}/json/list", 5))
        (OUT / "json_list.json").write_text(json.dumps(targets, indent=2, sort_keys=True))
        ws_url = targets[0]["webSocketDebuggerUrl"].replace("ws://0.0.0.0:", "ws://127.0.0.1:")
        ws = WS(ws_url)
        ws.call("Debugger.enable")
        ws.call("Runtime.enable")
        # Hit routes to force lazy handlers/modules if needed.
        for path in ["/", "/login", "/public-key", "/dashboard"]:
            try:
                wait_http(f"http://127.0.0.1:18081{path}", 3)
            except Exception:
                pass
        deadline = time.time() + 3
        while time.time() < deadline:
            try:
                yield_event(ws.recv_json(0.5))
            except Exception:
                pass
        wanted = {}
        for script_id, meta in sorted(scripts.items(), key=lambda kv: kv[1].get("url", "")):
            url = meta.get("url", "")
            if "/snapshot/chal/src/" not in url:
                continue
            resp = ws.call("Debugger.getScriptSource", {"scriptId": script_id})
            src = resp.get("result", {}).get("scriptSource", "")
            rel = url.split("/snapshot/chal/src/", 1)[1].replace("/", "__") or f"{script_id}.js"
            out_path = OUT / f"src__{rel}"
            out_path.write_text(src)
            wanted[url] = {
                "scriptId": script_id,
                "len": len(src),
                "sha256": hashlib.sha256(src.encode()).hexdigest(),
                "preview": src[:300],
            }
        (OUT / "script_inventory.json").write_text(json.dumps(wanted, indent=2, sort_keys=True))
        print(json.dumps(wanted, indent=2, sort_keys=True))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        subprocess.run(["docker", "rm", "-f", CONTAINER], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
