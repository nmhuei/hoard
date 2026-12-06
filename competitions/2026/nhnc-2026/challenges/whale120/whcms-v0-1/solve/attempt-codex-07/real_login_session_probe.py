#!/usr/bin/env python3
from __future__ import annotations

import contextlib
import hashlib
import http.cookiejar
import json
import os
import shutil
import signal
import socket
import sqlite3
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ATTEMPT = Path(__file__).resolve().parent
ROOT = ATTEMPT.parents[1]
DIST = ATTEMPT / "work" / "dist" / "dist"
WORK = ATTEMPT / "real_login_session_probe"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[override]
        return None


def free_port() -> int:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def wait_port(port: int, proc: subprocess.Popen[bytes], deadline: float = 10.0) -> None:
    end = time.time() + deadline
    last: Exception | None = None
    while time.time() < end:
        if proc.poll() is not None:
            raise RuntimeError(f"web exited early rc={proc.returncode}")
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.25):
                return
        except OSError as exc:
            last = exc
            time.sleep(0.1)
    raise RuntimeError(f"web did not listen on {port}: {last}")


def request_no_follow(opener: urllib.request.OpenerDirector, url: str, *, headers: dict[str, str] | None = None) -> dict:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        resp = opener.open(req, timeout=5)
    except urllib.error.HTTPError as err:
        resp = err
    body = resp.read(500).decode("utf-8", "replace")
    return {
        "status": getattr(resp, "code", None),
        "location": resp.headers.get("Location"),
        "set_cookie": resp.headers.get("Set-Cookie"),
        "body_head": body,
    }


def db_summary(db_path: Path) -> dict:
    con = sqlite3.connect(db_path)
    try:
        users = [
            {"id": i, "username": u, "role": r, "password_hash_sha256": hashlib.sha256(ph.encode()).hexdigest()}
            for i, u, r, ph in con.execute("select id, username, role, password_hash from users order by id")
        ]
        tables = list(con.execute("select name, sql from sqlite_master order by name"))
    finally:
        con.close()
    return {"tables": tables, "users_redacted": users}


def main() -> int:
    if WORK.exists():
        shutil.rmtree(WORK)
    for name in ["data", "config", "logs", "uploads", "run"]:
        (WORK / name).mkdir(parents=True, exist_ok=True)
    for binary in (DIST / "bin").glob("whcms-*"):
        binary.chmod(binary.stat().st_mode | 0o111)

    port = free_port()
    env = os.environ.copy()
    env.update(
        {
            "APP_ROOT": str(DIST),
            "DATA_DIR": str(WORK / "data"),
            "CONFIG_DIR": str(WORK / "config"),
            "LOG_DIR": str(WORK / "logs"),
            "UPLOAD_DIR": str(WORK / "uploads"),
            "DB_PATH": str(WORK / "data" / "whcms.sqlite"),
            "PUBLIC_KEY_PATH": str(WORK / "config" / "uov_public.bin"),
            "PRIVATE_KEY_PATH": str(WORK / "run" / "uov_private.json"),
            "SIGNER_SECRET_PATH": str(WORK / "run" / "signer_secret"),
            "SIGNER_URL": "http://127.0.0.1:9",
            "HTTP_PORT": str(port),
            "SIGNER_PORT": str(free_port()),
            "WS_SOCKET_PATH": str(WORK / "run" / "whws.sock"),
        }
    )

    init = subprocess.run(
        [str(DIST / "bin" / "whcms-init")],
        cwd=str(WORK),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=180,
        check=False,
    )
    (WORK / "init.stdout").write_bytes(init.stdout)
    (WORK / "init.stderr").write_bytes(init.stderr)
    if init.returncode != 0:
        raise RuntimeError(f"whcms-init rc={init.returncode}")
    if not Path(env["DB_PATH"]).exists():
        raise RuntimeError("whcms-init did not create DB")

    web_log = (WORK / "web.log").open("wb")
    web = subprocess.Popen([str(DIST / "bin" / "whcms-web")], cwd=str(WORK), env=env, stdout=web_log, stderr=subprocess.STDOUT)
    try:
        wait_port(port, web)
        base = f"http://127.0.0.1:{port}"
        candidates = [
            ("empty", {}),
            ("reader_empty", {"username": "reader", "password": ""}),
            ("reader_missing_password", {"username": "reader"}),
            ("reader_random", {"username": "reader", "password": "not-the-random-password"}),
            ("whale_empty", {"username": "whale", "password": ""}),
            ("whale_missing_password", {"username": "whale"}),
            ("missing_empty", {"username": "missing", "password": ""}),
            ("proto_empty", {"username": "__proto__", "password": ""}),
            ("constructor_empty", {"username": "constructor", "password": ""}),
            ("dup_user_reader_last", [("username", "whale"), ("username", "reader"), ("password", "")]),
            ("dup_user_whale_last", [("username", "reader"), ("username", "whale"), ("password", "")]),
            ("role_admin_only", {"username": "whale", "role": "admin"}),
        ]
        login_results = []
        for label, params in candidates:
            jar = http.cookiejar.CookieJar()
            opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), NoRedirect)
            query = urllib.parse.urlencode(params, doseq=True)
            result = request_no_follow(opener, base + "/login" + (f"?{query}" if query else ""))
            dash = request_no_follow(opener, base + "/dashboard")
            login_results.append(
                {
                    "label": label,
                    "query": query,
                    "login": result,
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
            "port": port,
            "init_returncode": init.returncode,
            "db": db_summary(Path(env["DB_PATH"])),
            "signer_secret_len": len(Path(env["SIGNER_SECRET_PATH"]).read_text().strip()),
            "private_key_len": Path(env["PRIVATE_KEY_PATH"]).stat().st_size,
            "public_key_len": Path(env["PUBLIC_KEY_PATH"]).stat().st_size,
            "login_results": login_results,
            "cookie_results": cookie_results,
        }
        (WORK / "report.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps(report, indent=2))
    finally:
        web.terminate()
        try:
            web.wait(timeout=3)
        except subprocess.TimeoutExpired:
            web.send_signal(signal.SIGKILL)
            web.wait(timeout=3)
        web_log.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
