#!/usr/bin/env python3
import http.client
import http.server
import json
import os
from pathlib import Path
import shutil
import socket
import socketserver
import sqlite3
import subprocess
import threading
import time
from urllib.parse import urlencode


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "live_dashboard_signer_influence"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-dashboard-sign"
WEB_PORT = 18095
SIGNER_PORT = 19105
KNOWN_READER_HASH = "c060a96bb165008e8cc72c309ab4359e3f3e2951d460250fe1c4e34c74bf998f"


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def free_port(port):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def reset_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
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
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_fake_signer(log):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            n = int(self.headers.get("content-length", "0") or "0")
            body = self.rfile.read(n)
            rec = {
                "path": self.path,
                "headers": {k.lower(): v for k, v in self.headers.items()},
                "body_raw": body.decode("utf-8", "replace"),
            }
            try:
                rec["body_json"] = json.loads(body)
            except Exception:
                rec["body_json"] = None
            log.append(rec)
            data = json.dumps({"token": "FAKE.TOKEN"}).encode()
            self.send_response(200)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *_args):
            return

    srv = ThreadingHTTPServer(("127.0.0.1", SIGNER_PORT), Handler)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return srv


def start_web():
    subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sh = "set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms; gosu whcms /app/bin/whcms-web"
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "--add-host", "host.docker.internal:host-gateway",
        "-p", f"127.0.0.1:{WEB_PORT}:3000",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "-e", f"SIGNER_URL=http://host.docker.internal:{SIGNER_PORT}",
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    return subprocess.Popen(cmd, stdout=(OUT / "web.stdout").open("wb"), stderr=(OUT / "web.stderr").open("wb"))


def web_request(method, path, headers=None, body=None):
    conn = http.client.HTTPConnection("127.0.0.1", WEB_PORT, timeout=5)
    conn.request(method, path, body=body, headers=headers or {})
    resp = conn.getresponse()
    data = resp.read()
    out = {
        "status": resp.status,
        "headers": {k.lower(): v for k, v in resp.getheaders()},
        "body_head": data[:300].decode("utf-8", "replace"),
    }
    conn.close()
    return out


def wait_ready():
    for _ in range(80):
        try:
            r = web_request("GET", "/")
            if r["status"] in (200, 302):
                return True
        except Exception:
            pass
        time.sleep(0.25)
    return False


def main():
    if not free_port(WEB_PORT) or not free_port(SIGNER_PORT):
        raise SystemExit("chosen local port already in use")
    reset_runtime()
    signer_log = []
    signer = start_fake_signer(signer_log)
    proc = start_web()
    result = {"requests": []}
    try:
        if not wait_ready():
            raise RuntimeError("web not ready")
        login = web_request("GET", "/login?" + urlencode({"username": "reader", "password": "readerpw"}))
        cookie = login["headers"].get("set-cookie", "").split(";", 1)[0]
        result["login"] = login
        result["cookie"] = cookie
        variants = [
            ("plain", "/dashboard", {}, None),
            ("query_admin", "/dashboard?username=whale&role=admin", {}, None),
            ("query_arrays", "/dashboard?username[]=whale&role[]=admin", {}, None),
            ("query_dupe", "/dashboard?username=reader&username=whale&role=member&role=admin", {}, None),
            ("headers", "/dashboard", {"x-whcms-internal": "dummy", "x-whcms-role": "admin"}, None),
            ("get_json_body", "/dashboard", {"content-type": "application/json"}, json.dumps({"username": "whale", "role": ["admin"]})),
        ]
        for label, path, headers, body in variants:
            before = len(signer_log)
            h = {"Cookie": cookie}
            h.update(headers)
            resp = web_request("GET", path, headers=h, body=body)
            result["requests"].append({
                "label": label,
                "path": path,
                "response": resp,
                "new_signer_calls": signer_log[before:],
            })
    finally:
        subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if proc.poll() is None:
            proc.kill()
        signer.shutdown()
    result["all_signer_calls"] = signer_log
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "login_status": result.get("login", {}).get("status"),
        "cookie_prefix": result.get("cookie", "")[:12],
        "calls": [
            {
                "label": req["label"],
                "bodies": [c.get("body_json") for c in req["new_signer_calls"]],
            }
            for req in result["requests"]
        ],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
