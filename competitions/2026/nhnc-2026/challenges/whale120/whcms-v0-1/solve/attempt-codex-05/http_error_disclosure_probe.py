#!/usr/bin/env python3
import http.client
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import time
from urllib.parse import urlencode


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "http_error_disclosure_probe"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-http-error"
WEB_PORT = 18125
KNOWN_READER_HASH = "c060a96bb165008e8cc72c309ab4359e3f3e2951d460250fe1c4e34c74bf998f"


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
    import sqlite3
    db = sqlite3.connect(RUNTIME / "data" / "whcms.sqlite")
    db.execute("update users set password_hash=? where username='reader'", (KNOWN_READER_HASH,))
    db.commit()
    db.close()
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_web():
    subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sh = "set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms; gosu whcms /app/bin/whcms-web"
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-p", f"127.0.0.1:{WEB_PORT}:3000",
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
    return subprocess.Popen(cmd, stdout=(OUT / "web.stdout").open("wb"), stderr=(OUT / "web.stderr").open("wb"))


def req(method, path, headers=None, body=b""):
    conn = http.client.HTTPConnection("127.0.0.1", WEB_PORT, timeout=5)
    conn.request(method, path, body=body, headers=headers or {})
    resp = conn.getresponse()
    data = resp.read()
    conn.close()
    text = data.decode("utf-8", "replace")
    return {
        "method": method,
        "path": path,
        "status": resp.status,
        "headers": {k.lower(): v for k, v in resp.getheaders()},
        "body_head": text[:2000],
        "body_len": len(data),
    }


def wait_ready():
    for _ in range(80):
        try:
            if req("GET", "/")["status"] in (200, 302):
                return True
        except Exception:
            pass
        time.sleep(0.25)
    return False


def main():
    if not free_port(WEB_PORT):
        raise SystemExit("chosen local port already in use")
    reset_runtime()
    proc = start_web()
    result = {"cases": []}
    try:
        if not wait_ready():
            raise RuntimeError("web not ready")
        login = req("GET", "/login?" + urlencode({"username": "reader", "password": "readerpw"}))
        cookie = login["headers"].get("set-cookie", "").split(";", 1)[0]
        result["login"] = login
        result["cookie_prefix"] = cookie[:16]
        cases = [
            ("bad_percent_root", "GET", "/%", {}, b""),
            ("bad_percent_post", "GET", "/post/%", {}, b""),
            ("nul_post_id", "GET", "/post/1%00", {}, b""),
            ("bad_json_unauth", "POST", "/dashboard/posts", {"content-type": "application/json"}, b"{"),
            ("bad_json_auth", "POST", "/dashboard/posts", {"content-type": "application/json", "cookie": cookie}, b"{"),
            ("json_cookie_object", "GET", "/dashboard", {"cookie": 'sid=j:{"toString":"x","valueOf":"y"}'}, b""),
            ("json_cookie_array", "GET", "/dashboard", {"cookie": 'sid=j:["x","y"]'}, b""),
            ("json_cookie_null", "GET", "/dashboard", {"cookie": "sid=j:null"}, b""),
            ("malformed_cookie_quote", "GET", "/dashboard", {"cookie": 'sid="unterminated'}, b""),
            ("multipart_bad_boundary", "POST", "/upload", {"content-type": "multipart/form-data; boundary=bad", "cookie": cookie}, b"--notbad\r\nx\r\n"),
            ("urlencoded_bad_charset", "POST", "/dashboard/posts", {"content-type": "application/x-www-form-urlencoded; charset=x-bad", "cookie": cookie}, b"title=x&body=y"),
        ]
        for label, method, path, headers, body in cases:
            try:
                got = req(method, path, headers, body)
            except Exception as e:
                got = {"error": type(e).__name__, "message": str(e), "method": method, "path": path}
            got["label"] = label
            result["cases"].append(got)
    finally:
        subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    leak_terms = ["signer_secret", "uov_private", "password_hash", "PRIVATE_KEY", "SIGNER_SECRET", "/run/whcms", "/app/data", "WHUOV10-private"]
    summary_cases = []
    for c in result["cases"]:
        body = c.get("body_head", "")
        summary_cases.append({
            "label": c["label"],
            "status": c.get("status"),
            "error": c.get("error"),
            "body_len": c.get("body_len"),
            "leak_terms": [t for t in leak_terms if t in body],
            "stack_like": ("Error:" in body or "TypeError" in body or "SyntaxError" in body or "at " in body),
            "preview": body[:180].replace("\n", "\\n"),
        })
    summary = {
        "case_count": len(result["cases"]),
        "status_counts": {str(s): sum(1 for c in result["cases"] if c.get("status") == s) for s in sorted({c.get("status") for c in result["cases"] if c.get("status") is not None})},
        "interesting": [c for c in summary_cases if c["leak_terms"] or c["stack_like"] or c["status"] in (500, 502, 503)],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
