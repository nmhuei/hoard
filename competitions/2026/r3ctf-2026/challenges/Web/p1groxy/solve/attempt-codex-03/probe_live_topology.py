#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import base64
import socket
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path


ATT = Path(__file__).resolve().parent
COMP = ATT.parents[4]
ENV = COMP / ".env"
BASE = "https://ctf2026.r3kapig.com"
GAME = 1
CHAL = 6
OUT = ATT / "live_topology"
LOG = ATT / "live_topology.log"


def load_env() -> dict[str, str]:
    vals: dict[str, str] = {}
    if ENV.exists():
        for line in ENV.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            vals[k] = v.strip().strip('"').strip("'")
    vals.update({k: v for k, v in os.environ.items() if k.startswith("R3CTF_")})
    return vals


def api(path: str, method: str = "GET") -> object:
    env = load_env()
    req = urllib.request.Request(BASE + path, method=method)
    if env.get("R3CTF_USERNAME") and env.get("R3CTF_PASSWORD"):
        raw = f"{env['R3CTF_USERNAME']}:{env['R3CTF_PASSWORD']}".encode()
        req.add_header("Authorization", "Basic " + base64.b64encode(raw).decode())
    elif env.get("R3CTF_TOKEN"):
        req.add_header("Authorization", "Bearer " + env["R3CTF_TOKEN"])
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"api {method} {path} HTTP {e.code}: {body}")


def raw_http(address: str, target: str) -> bytes:
    host, port_s = address.rsplit(":", 1)
    port = int(port_s)
    req = f"GET {target} HTTP/1.1\r\nHost: {host}\r\nAccept: */*\r\nConnection: close\r\n\r\n".encode()
    data = bytearray()
    with socket.create_connection((host, port), timeout=8) as s:
        s.settimeout(8)
        s.sendall(req)
        while True:
            try:
                chunk = s.recv(65536)
            except socket.timeout:
                break
            if not chunk:
                break
            data.extend(chunk)
    return bytes(data)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    lines: list[str] = []
    for attempt in range(4):
        try:
            api(f"/api/game/{GAME}/challenge/{CHAL}/instance", method="POST")
            lines.append(f"instance-start-attempt-{attempt}=ok")
            time.sleep(2)
            break
        except Exception as e:
            lines.append(f"instance-start-attempt-{attempt}={e}")
            time.sleep(10)
    instances = api(f"/api/game/{GAME}/instance")
    (OUT / "instances.json").write_text(json.dumps(instances, indent=2, sort_keys=True))
    candidates: list[str] = []
    blob = instances if isinstance(instances, list) else instances.get("data", instances)
    for inst in blob if isinstance(blob, list) else []:
        if not isinstance(inst, dict):
            continue
        if inst.get("challenge_id") != CHAL and inst.get("challenge", {}).get("id") != CHAL:
            continue
        for ep in inst.get("exposed_ports", []) or []:
            addr = ep.get("address") if isinstance(ep, dict) else None
            if addr:
                candidates.append(addr)
    candidates = list(dict.fromkeys(candidates))
    lines.append(f"addresses={candidates}")
    for addr in candidates:
        for target in ["/", "/status", "/api/status", "/healthz", "/flag.txt"]:
            try:
                resp = raw_http(addr, target)
            except Exception as e:
                resp = f"ERROR {type(e).__name__}: {e}".encode()
            safe = addr.replace(":", "_") + target.replace("/", "_")
            (OUT / f"{safe or 'root'}.bin").write_bytes(resp)
            first = resp.split(b"\r\n", 1)[0].decode("latin1", "replace")
            flaggy = any(x in resp for x in [b"R3CTF{", b"r3ctf{", b"FLAG", b"flag"])
            server = b"Server: gunicorn" in resp
            lines.append(f"{addr} {target} first={first!r} flaggy={flaggy} gunicorn_header={server} bytes={len(resp)}")
    LOG.write_text("\n".join(lines) + "\n")
    print(LOG.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
