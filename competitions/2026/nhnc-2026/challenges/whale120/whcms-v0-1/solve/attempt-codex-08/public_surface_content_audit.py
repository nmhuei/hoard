#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import http.client
import json
import os
import re
import shutil
import socket
import sqlite3
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "public_surface_content_audit"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex08-public-content"
PORT = 18128


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def chmod_tree(root: Path):
    for p in root.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def init_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    seed = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in [
        "data/whcms.sqlite",
        "data/admin-note.txt",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
        "run/signer_secret",
    ]:
        shutil.copy2(seed / rel, RUNTIME / rel)
    chmod_tree(OUT)


def start_web():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -euo pipefail
gosu whcms /app/bin/whcms-web > /work/solve/attempt-codex-08/public_surface_content_audit/web.stdout 2> /work/solve/attempt-codex-08/public_surface_content_audit/web.stderr
""".strip()
    cmd = [
        "docker",
        "run",
        "--name",
        NAME,
        "--rm",
        "--platform",
        "linux/amd64",
        "-p",
        f"127.0.0.1:{PORT}:3000",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{RUNTIME / 'data'}:/app/data",
        "-v",
        f"{RUNTIME / 'config'}:/app/config",
        "-v",
        f"{RUNTIME / 'logs'}:/app/logs",
        "-v",
        f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v",
        f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(100):
        try:
            with socket.create_connection(("127.0.0.1", PORT), timeout=0.3) as s:
                s.sendall(b"GET / HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n")
                if s.recv(64).startswith(b"HTTP/"):
                    return proc
        except OSError:
            pass
        if proc.poll() is not None:
            break
        time.sleep(0.2)
    raise RuntimeError("web did not become ready")


def request(path: str):
    conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=5)
    conn.request("GET", path, headers={"Host": "127.0.0.1"})
    resp = conn.getresponse()
    data = resp.read()
    headers = dict(resp.getheaders())
    conn.close()
    return {"path": path, "status": resp.status, "headers": headers, "body": data.decode("utf-8", "replace")}


def db_snapshot():
    conn = sqlite3.connect(RUNTIME / "data" / "whcms.sqlite")
    out = {}
    for table in ["users", "posts"]:
        try:
            cur = conn.execute(f"select * from {table}")
            cols = [d[0] for d in cur.description]
            out[table] = [dict(zip(cols, row)) for row in cur.fetchall()]
        except sqlite3.DatabaseError as e:
            out[table] = {"error": str(e)}
    conn.close()
    return out


def scan_text(label: str, text: str):
    patterns = {
        "flag_like": r"(?:NHNC|FLAG|flag)\{[^}\n]{4,120}\}",
        "token_like": r"\bv1\|username=[^.\s<]{1,80}\.[0-9a-fA-F]{40,120}\b|[A-Za-z0-9_-]{20,}\.[0-9a-fA-F]{40,120}",
        "hex64": r"\b[0-9a-fA-F]{64}\b",
        "route_like": r"['\"](/[A-Za-z0-9_./?=&:-]{2,80})['\"]",
        "data_token": r"data-token=['\"][^'\"]+['\"]",
    }
    hits = {}
    for name, pat in patterns.items():
        vals = sorted(set(re.findall(pat, text)))
        if vals:
            hits[name] = vals[:30]
    return {"label": label, "hits": hits}


def main():
    init_runtime()
    proc = None
    pages = []
    try:
        proc = start_web()
        paths = ["/", "/login", "/public-key", "/assets/style.css", "/assets/realtime.js"]
        for i in range(1, 31):
            paths.append(f"/post/{i}")
        for path in paths:
            try:
                pages.append(request(path))
            except Exception as e:
                pages.append({"path": path, "error": repr(e)})
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    snap = db_snapshot()
    scans = [scan_text(p.get("path", "?"), p.get("body", "")) for p in pages if "body" in p]
    public_status = {p.get("path"): [p.get("status"), len(p.get("body", ""))] for p in pages}
    summary = {
        "public_status": public_status,
        "db_posts": snap.get("posts"),
        "scan_hits": [s for s in scans if s["hits"]],
        "user_hash_prefixes": [
            {k: (v[:12] if k == "password_hash" and isinstance(v, str) else v) for k, v in row.items()}
            for row in snap.get("users", [])
        ],
    }
    (OUT / "pages.json").write_text(json.dumps(pages, indent=2) + "\n")
    (OUT / "db_snapshot.json").write_text(json.dumps(snap, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
