#!/usr/bin/env python3
from __future__ import annotations

import contextlib
import http.cookiejar
import json
import os
import shutil
import signal
import socket
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
WORK = ATTEMPT / "docker_real_login_session_probe"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex02-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[override]
        return None


def free_port() -> int:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    return env


def wait_http(port: int, proc: subprocess.Popen[bytes], deadline: float = 180.0) -> None:
    end = time.time() + deadline
    last: Exception | None = None
    while time.time() < end:
        if proc.poll() is not None:
            raise RuntimeError(f"container exited early rc={proc.returncode}")
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=0.5).read(1)
            return
        except Exception as exc:
            last = exc
            time.sleep(0.5)
    raise RuntimeError(f"web did not listen on localhost:{port}: {last}")


def request_no_follow(opener: urllib.request.OpenerDirector, url: str, *, headers: dict[str, str] | None = None) -> dict:
    try:
        resp = opener.open(urllib.request.Request(url, headers=headers or {}, method="GET"), timeout=5)
    except urllib.error.HTTPError as err:
        resp = err
    body = resp.read(700).decode("utf-8", "replace")
    return {
        "status": getattr(resp, "code", None),
        "location": resp.headers.get("Location"),
        "set_cookie": resp.headers.get("Set-Cookie"),
        "body_head": body,
    }


def main() -> int:
    if WORK.exists():
        shutil.rmtree(WORK)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (WORK / sub).mkdir(parents=True, exist_ok=True)
    port = free_port()
    signer_port = free_port()
    name = f"whcms-codex07-login-{os.getpid()}"
    container_cmd = f"""
set -euo pipefail
mkdir -p /work/data /work/config /work/logs /work/uploads /work/run
export APP_ROOT=/app
export DATA_DIR=/work/data
export CONFIG_DIR=/work/config
export LOG_DIR=/work/logs
export UPLOAD_DIR=/work/uploads
export DB_PATH=/work/data/whcms.sqlite
export PUBLIC_KEY_PATH=/work/config/uov_public.bin
export PRIVATE_KEY_PATH=/work/run/uov_private.json
export SIGNER_SECRET_PATH=/work/run/signer_secret
export SIGNER_URL=http://127.0.0.1:{signer_port}
export HTTP_PORT=8080
export SIGNER_PORT={signer_port}
export WS_SOCKET_PATH=/work/run/whws.sock
/app/bin/whcms-init >/work/logs/init.stdout 2>/work/logs/init.stderr
/app/bin/whcms-web >/work/logs/web.stdout 2>/work/logs/web.stderr
"""
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        name,
        "--platform",
        "linux/amd64",
        "-p",
        f"127.0.0.1:{port}:8080",
        "-v",
        f"{WORK}:/work",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        container_cmd,
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env())
    try:
        wait_http(port, proc)
        base = f"http://127.0.0.1:{port}"
        login_candidates = [
            ("empty", []),
            ("reader_empty", [("username", "reader"), ("password", "")]),
            ("reader_missing_password", [("username", "reader")]),
            ("reader_random", [("username", "reader"), ("password", "not-the-random-password")]),
            ("whale_empty", [("username", "whale"), ("password", "")]),
            ("whale_missing_password", [("username", "whale")]),
            ("missing_empty", [("username", "missing"), ("password", "")]),
            ("proto_empty", [("username", "__proto__"), ("password", "")]),
            ("constructor_empty", [("username", "constructor"), ("password", "")]),
            ("dup_user_reader_last", [("username", "whale"), ("username", "reader"), ("password", "")]),
            ("dup_user_whale_last", [("username", "reader"), ("username", "whale"), ("password", "")]),
            ("role_admin_only", [("username", "whale"), ("role", "admin")]),
        ]
        login_results = []
        for label, pairs in login_candidates:
            jar = http.cookiejar.CookieJar()
            opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), NoRedirect)
            query = urllib.parse.urlencode(pairs, doseq=True)
            login = request_no_follow(opener, base + "/login" + (f"?{query}" if query else ""))
            dash = request_no_follow(opener, base + "/dashboard")
            login_results.append(
                {
                    "label": label,
                    "query": query,
                    "login": login,
                    "cookie_count": len(list(jar)),
                    "cookies": [{"name": c.name, "value_len": len(c.value), "value_head": c.value[:8]} for c in jar],
                    "dashboard_after": dash,
                }
            )
        cookie_results = []
        for sid in ["", "bad", "__proto__", "constructor", "toString", "0" * 48, "f" * 48, "../run/signer_secret"]:
            jar = http.cookiejar.CookieJar()
            opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), NoRedirect)
            cookie_results.append({"sid": sid, "dashboard": request_no_follow(opener, base + "/dashboard", headers={"Cookie": f"sid={sid}"})})
        report = {
            "image": IMAGE,
            "container": name,
            "port": port,
            "login_results": login_results,
            "cookie_results": cookie_results,
            "runtime_files": sorted(str(p.relative_to(WORK)) for p in WORK.rglob("*") if p.is_file()),
        }
        (WORK / "report.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps(report, indent=2))
    finally:
        subprocess.run(["docker", "rm", "-f", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=docker_env())
        try:
            out, err = proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            proc.send_signal(signal.SIGKILL)
            out, err = proc.communicate(timeout=5)
        (WORK / "docker.stdout").write_bytes(out or b"")
        (WORK / "docker.stderr").write_bytes(err or b"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
