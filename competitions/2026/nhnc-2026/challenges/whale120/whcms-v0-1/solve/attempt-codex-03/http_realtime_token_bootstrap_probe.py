#!/usr/bin/env python3
import http.client
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from urllib.parse import quote


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "http_realtime_token_bootstrap_probe"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex03-http-token-bootstrap"
PORT = 18088


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    src = ATTEMPT / "docker_runtime_samples" / "run-0"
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
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = (
        "set -eu; "
        "gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-03/http_realtime_token_bootstrap_probe/signer.stdout 2> /work/solve/attempt-codex-03/http_realtime_token_bootstrap_probe/signer.stderr & "
        "gosu whcms /app/bin/whcms-web > /work/solve/attempt-codex-03/http_realtime_token_bootstrap_probe/web.stdout 2> /work/solve/attempt-codex-03/http_realtime_token_bootstrap_probe/web.stderr & "
        "sleep 300"
    )
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{PORT}:3000",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(80):
        if proc.poll() is not None:
            break
        try:
            conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=0.4)
            conn.request("GET", "/")
            res = conn.getresponse()
            res.read()
            conn.close()
            if res.status == 200:
                return proc
        except Exception:
            pass
        time.sleep(0.25)
    raise RuntimeError("web not ready")


def signer_token(username, role):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
    req = (
        b"POST /sign-token HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nContent-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode()
        + f"x-whcms-internal: {secret}\r\n".encode()
        + b"Connection: close\r\n\r\n"
        + body
    )
    sh = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    for _ in range(30):
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=5)
        raw = got.stdout.decode("utf-8", "replace")
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            _, _, resp_body = raw.partition("\r\n\r\n")
            return json.loads(resp_body)["token"]
        time.sleep(0.2)
    raise RuntimeError("signer did not mint token")


def http_req(method, path, headers=None, body=b""):
    headers = headers or {}
    conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=4)
    conn.request(method, path, body=body, headers=headers)
    res = conn.getresponse()
    data = res.read(500).decode("utf-8", "replace")
    out = {
        "method": method,
        "path": path[:240],
        "status": res.status,
        "location": res.getheader("location"),
        "set_cookie": res.getheader("set-cookie"),
        "body_prefix": data,
    }
    conn.close()
    return out


def main():
    copy_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = start_container()
        token = signer_token("whale", "admin")
        result["token_prefix"] = token[:40]
        qtok = quote(token, safe="")
        headersets = {
            "authorization_bearer": {"Authorization": f"Bearer {token}"},
            "x_whcms_token": {"x-whcms-token": token},
            "x_realtime_token": {"x-whcms-realtime": token},
            "cookie_token": {"Cookie": f"token={token}"},
            "cookie_sid_token": {"Cookie": f"sid={token}"},
            "cookie_realtime": {"Cookie": f"realtime={token}"},
        }
        for label, headers in headersets.items():
            for path in ["/dashboard", "/upload", "/dashboard/posts"]:
                result["tests"].append({"label": label, **http_req("GET", path, headers=headers)})
        for path in [f"/dashboard?token={qtok}", f"/dashboard?auth={qtok}", f"/upload?token={qtok}"]:
            result["tests"].append({"label": "query_token", **http_req("GET", path)})
        form = f"token={qtok}&auth={qtok}&title=x&body=y&public=1".encode()
        for path in ["/dashboard/posts", "/upload"]:
            result["tests"].append({
                "label": "form_token",
                **http_req("POST", path, headers={"Content-Type": "application/x-www-form-urlencoded", "Content-Length": str(len(form))}, body=form),
            })
        result["accepted_like_session"] = [
            t for t in result["tests"]
            if not (t["status"] in (301, 302, 303, 307, 308) and t.get("location") == "/login")
            and t["status"] not in (401, 403)
        ]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "test_count": len(result["tests"]),
        "accepted_like_session": [
            {"label": t["label"], "method": t["method"], "path": t["path"], "status": t["status"], "location": t["location"]}
            for t in result["accepted_like_session"]
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
