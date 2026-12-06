#!/usr/bin/env python3
from __future__ import annotations

import contextlib
import json
import os
import shutil
import socket
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "debug_env_real_route_probe"
RUNTIME = OUT / "runtime"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
NAME = "whcms-codex09-debug-env-real"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env(), timeout=timeout)


def free_port() -> int:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def prepare() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    for source_rel in [
        "data/whcms.sqlite",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
        "run/signer_secret",
    ]:
        dst = RUNTIME / source_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / source_rel, dst)


def start_stack(port: int) -> subprocess.Popen:
    run(["docker", "rm", "-f", NAME], timeout=15)
    script = f"""
set -euo pipefail
printf '%s\\n' 'NHNC{{DEBUG_ENV_LOCAL_FLAG}}' >/flag.txt
chown root:root /flag.txt
chmod 0400 /flag.txt
export NODE_ENV=development DEBUG=1 WHCMS_DEBUG=1 ENABLE_DEBUG=1 DEV=1 ADMIN_DEBUG=1 WHCMS_DEV_ROUTES=1
export APP_ROOT=/app
export DATA_DIR=/app/data
export CONFIG_DIR=/app/config
export LOG_DIR=/app/logs
export UPLOAD_DIR=/app/uploads
export DB_PATH=/app/data/whcms.sqlite
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export PRIVATE_KEY_PATH=/run/whcms/uov_private.json
export SIGNER_SECRET_PATH=/run/whcms/signer_secret
export SIGNER_URL=http://127.0.0.1:9100
export HTTP_PORT=3000
export SIGNER_PORT=9100
export WS_SOCKET_PATH=/run/whcms/whws.sock
mkdir -p /app/data /app/config /app/logs /app/uploads /run/whcms
chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms
gosu whcms /app/bin/whcms-signer >/work/{rel(OUT / 'signer.stdout')} 2>/work/{rel(OUT / 'signer.stderr')} &
gosu whcms /app/bin/whws >/work/{rel(OUT / 'whws.stdout')} 2>/work/{rel(OUT / 'whws.stderr')} &
gosu whcms /app/bin/whcms-web >/work/{rel(OUT / 'web.stdout')} 2>/work/{rel(OUT / 'web.stderr')} &
wait
"""
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        NAME,
        "-p",
        f"127.0.0.1:{port}:3000",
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
        "--platform",
        "linux/amd64",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        script,
    ]
    return subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"), env=docker_env())


def request(opener, url: str, method: str = "GET") -> dict:
    req = urllib.request.Request(url, method=method)
    try:
        resp = opener.open(req, timeout=6)
    except urllib.error.HTTPError as err:
        resp = err
    raw = resp.read()
    return {"status": getattr(resp, "code", None), "headers": dict(resp.headers), "body_len": len(raw), "body_sample": raw[:700].decode("utf-8", "replace")}


def wait_ready(proc: subprocess.Popen, port: int) -> None:
    opener = urllib.request.build_opener(NoRedirect)
    deadline = time.time() + 60
    last = None
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"container exited early rc={proc.returncode}")
        try:
            res = request(opener, f"http://127.0.0.1:{port}/login")
            if res["status"] == 200:
                return
            last = res["status"]
        except Exception as exc:
            last = repr(exc)
        time.sleep(0.25)
    raise RuntimeError(f"not ready: {last}")


def main() -> int:
    prepare()
    port = free_port()
    proc = start_stack(port)
    opener = urllib.request.build_opener(NoRedirect)
    base = f"http://127.0.0.1:{port}"
    paths = ["/debug", "/debug/routes", "/admin", "/readflag", "/flag.txt", "/env", "/routes", "/health", "/public-key", "/post/%zz"]
    try:
        wait_ready(proc, port)
        rows = [{"path": p, "response": request(opener, base + p)} for p in paths]
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    summary = {
        "port": port,
        "rows": [
            {"path": r["path"], "status": r["response"]["status"], "body_len": r["response"]["body_len"], "body_sample": r["response"]["body_sample"][:220]}
            for r in rows
        ],
        "flag_paths": [r["path"] for r in rows if "NHNC{" in r["response"]["body_sample"] or "DEBUG_ENV_LOCAL_FLAG" in r["response"]["body_sample"]],
        "non_generic": [r["path"] for r in rows if r["response"]["status"] not in (404, 500)],
    }
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
