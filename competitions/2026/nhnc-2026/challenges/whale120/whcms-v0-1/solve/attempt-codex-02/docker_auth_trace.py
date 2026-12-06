#!/usr/bin/env python3
import argparse
import hashlib
import http.server
import json
import os
from pathlib import Path
import secrets
import shutil
import socketserver
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar


NEEDLE = b"// /////////////////////////////////////////////////////////////////\n// PATCH CHILD_PROCESS /////////////////////////////////////////////\n// /////////////////////////////////////////////////////////////////"


class Signer(http.server.BaseHTTPRequestHandler):
    transcript = []

    def do_POST(self):
        n = int(self.headers.get("content-length", "0") or "0")
        body = self.rfile.read(n)
        rec = {
            "path": self.path,
            "headers": dict(self.headers.items()),
            "body": body.decode("utf-8", "replace"),
        }
        Signer.transcript.append(rec)
        out = json.dumps({"token": "TRACE.FAKE.TOKEN"}).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *args):
        return


def patch_binary(src: Path, dst: Path, hook_container_path: str):
    data = bytearray(src.read_bytes())
    pos = data.find(NEEDLE)
    if pos < 0:
        raise RuntimeError("pkg prelude patch needle not found")
    inj = f"Module._load({hook_container_path!r},null,true);\n".encode()
    if len(inj) > len(NEEDLE):
        raise RuntimeError(f"hook injection too long: {len(inj)} > {len(NEEDLE)}")
    data[pos:pos + len(inj)] = inj
    data[pos + len(inj):pos + len(NEEDLE)] = b" " * (len(NEEDLE) - len(inj))
    dst.write_bytes(data)
    dst.chmod(0o755)


def write_runtime(base: Path, dist: Path):
    if base.exists():
        shutil.rmtree(base)
    for name in ["data", "config", "logs", "uploads", "run", "hooked"]:
        (base / name).mkdir(parents=True, exist_ok=True)
    (base / "config/uov_public.bin").write_bytes(
        b"WHUOV10\0" + bytes([251, 16, 24, 40]) + secrets.token_bytes(16) + bytes(16 * (1 + 40 + 820))
    )
    (base / "run/signer_secret").write_text("dummysecret", encoding="utf-8")
    (base / "run/uov_private.json").write_text("{}", encoding="utf-8")
    con = sqlite3.connect(base / "data/whcms.sqlite")
    con.executescript(
        """
        CREATE TABLE users(
          id integer primary key autoincrement,
          username text unique not null,
          role text not null,
          password_hash text not null
        );
        CREATE TABLE posts(
          id integer primary key autoincrement,
          title text not null,
          body text not null,
          public integer not null,
          author text not null,
          created_at text not null
        );
        """
    )
    for username, role, password in [("whale", "admin", "whalepw"), ("reader", "member", "readerpw")]:
        con.execute(
            "insert into users(username,role,password_hash) values(?,?,?)",
            (username, role, hashlib.sha256(password.encode()).hexdigest()),
        )
    con.execute(
        "insert into posts(title,body,public,author,created_at) values(?,?,?,?,datetime('now'))",
        ("Pub", "Body", 1, "whale"),
    )
    con.commit()
    con.close()
    if not (dist / "views/login.html").exists():
        raise RuntimeError(f"bad APP_ROOT candidate: {dist}")


def http_req(base, path, cookies=None, method="GET", data=None, headers=None, allow_redirects=True):
    cj = cookies or CookieJar()
    handlers = [urllib.request.HTTPCookieProcessor(cj)]
    if not allow_redirects:
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, hdrs, newurl):
                return None
        handlers.append(NoRedirect())
    opener = urllib.request.build_opener(*handlers)
    url = urllib.parse.urljoin(base, path)
    body = None
    h = dict(headers or {})
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        h.setdefault("content-type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url, data=body, method=method, headers=h)
    try:
        with opener.open(req, timeout=3) as r:
            raw = r.read()
            return {"status": r.status, "url": r.geturl(), "headers": dict(r.headers.items()), "body": raw[:2000].decode("utf-8", "replace")}
    except urllib.error.HTTPError as e:
        raw = e.read()
        return {"status": e.code, "url": url, "headers": dict(e.headers.items()), "body": raw[:2000].decode("utf-8", "replace")}
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e), "url": url}


def cookie_value(set_cookie: str, name: str):
    if not set_cookie:
        return None
    for part in set_cookie.split(","):
        first = part.strip().split(";", 1)[0]
        if first.startswith(name + "="):
            return first.split("=", 1)[1]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="auth_trace_summary.json")
    ap.add_argument("--image", default="whcms-codex02-init:latest")
    ap.add_argument("--http-port", type=int, default=18480)
    ap.add_argument("--signer-port", type=int, default=19480)
    args = ap.parse_args()

    attempt = Path(__file__).resolve().parent
    challenge = attempt.parent.parent
    dist = attempt / "work/handout-extract/dist"
    runtime = attempt / "work/auth-hook-runtime"
    hook = "/attempt/auth_hook_trace.js"
    patched = runtime / "hooked/whcms-web-authhook"
    src_bin = dist / "bin/whcms-web"

    write_runtime(runtime, dist)
    patch_binary(src_bin, patched, hook)

    socketserver.TCPServer.allow_reuse_address = True
    signer = socketserver.TCPServer(("127.0.0.1", args.signer_port), Signer)
    signer_thread = threading.Thread(target=signer.serve_forever, daemon=True)
    signer_thread.start()

    envs = {
        "APP_ROOT": "/attempt/work/handout-extract/dist",
        "DATA_DIR": "/attempt/work/auth-hook-runtime/data",
        "CONFIG_DIR": "/attempt/work/auth-hook-runtime/config",
        "LOG_DIR": "/attempt/work/auth-hook-runtime/logs",
        "UPLOAD_DIR": "/attempt/work/auth-hook-runtime/uploads",
        "DB_PATH": "/attempt/work/auth-hook-runtime/data/whcms.sqlite",
        "PUBLIC_KEY_PATH": "/attempt/work/auth-hook-runtime/config/uov_public.bin",
        "PRIVATE_KEY_PATH": "/attempt/work/auth-hook-runtime/run/uov_private.json",
        "SIGNER_SECRET_PATH": "/attempt/work/auth-hook-runtime/run/signer_secret",
        "SIGNER_URL": f"http://host.docker.internal:{args.signer_port}",
        "HTTP_PORT": str(args.http_port),
        "WS_SOCKET_PATH": "/attempt/work/auth-hook-runtime/run/whws.sock",
        "WHCMS_HOOK_LOG": "/attempt/work/auth-hook-runtime/hook.log",
    }
    docker_cmd = [
        "docker", "run", "--rm", "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{args.http_port}:{args.http_port}",
        "-v", f"{attempt}:/attempt",
    ]
    for k, v in envs.items():
        docker_cmd += ["-e", f"{k}={v}"]
    docker_cmd += ["--entrypoint", "/bin/bash", args.image, "-lc", f"chmod +x {patched.as_posix().replace(str(attempt), '/attempt')} && /attempt/work/auth-hook-runtime/hooked/whcms-web-authhook"]

    web_log = runtime / "web.log"
    with web_log.open("wb") as wf:
        proc = subprocess.Popen(docker_cmd, stdout=wf, stderr=subprocess.STDOUT)
    base = f"http://127.0.0.1:{args.http_port}/"
    transcript = []
    try:
        for _ in range(80):
            res = http_req(base, "")
            if res.get("status") == 200:
                transcript.append({"step": "ready", "res": res})
                break
            time.sleep(0.25)
        else:
            transcript.append({"step": "ready_failed", "web_log": web_log.read_text(errors="replace")[-4000:]})
            raise RuntimeError("web did not become ready")

        cj = CookieJar()
        login_res = http_req(base, "login?username=reader&password=readerpw", cj, allow_redirects=False)
        sid = cookie_value(login_res.get("headers", {}).get("Set-Cookie"), "sid")
        transcript.append({"step": "login_reader", "res": login_res, "sid": sid, "cookies": [c.name + "=" + c.value for c in cj]})
        transcript.append({"step": "dashboard_reader_cookiejar", "res": http_req(base, "dashboard", cj), "cookies": [c.name + "=" + c.value for c in cj]})
        if sid:
            transcript.append({"step": "dashboard_reader_raw_sid", "res": http_req(base, "dashboard", None, headers={"Cookie": f"sid={sid}"})})
            transcript.append({"step": "post_reader_raw_sid", "res": http_req(base, "dashboard/posts", None, method="POST", data={"title": "Trace", "body": "TraceBody"}, headers={"Cookie": f"sid={sid}"}, allow_redirects=False)})
        transcript.append({"step": "logout_raw_sid", "res": http_req(base, "logout", None, headers={"Cookie": f"sid={sid or ''}"}, allow_redirects=False)})
        transcript.append({"step": "dashboard_after_logout", "res": http_req(base, "dashboard", None, headers={"Cookie": f"sid={sid or ''}"}, allow_redirects=False)})

        forged = CookieJar()
        # urllib CookieJar construction is verbose; raw Cookie header is enough for this trace.
        for val in ["reader", "whale", "admin", "00000000000000000000000000000000", "__proto__", "constructor"]:
            transcript.append({"step": f"raw_sid_{val}", "res": http_req(base, "dashboard", None, headers={"Cookie": f"sid={val}"}, allow_redirects=False)})
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=4)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=4)
        signer.shutdown()

    hook_log = (runtime / "hook.log").read_text(errors="replace") if (runtime / "hook.log").exists() else ""
    summary = {
        "docker_cmd": docker_cmd,
        "transcript": transcript,
        "signer_transcript": Signer.transcript,
        "hook_log_tail": hook_log[-30000:],
        "web_log_tail": web_log.read_text(errors="replace")[-8000:] if web_log.exists() else "",
    }
    out = attempt / args.out
    out.write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    print("wrote", out)
    print("steps", [x["step"] for x in transcript])
    print("signer_calls", len(Signer.transcript))
    print("hook_log_bytes", len(hook_log))
    print(hook_log[-6000:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
