#!/usr/bin/env python3
from __future__ import annotations

import contextlib
import hashlib
import html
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
import zipfile
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "runtime_render_hook_probe"
RUNTIME = OUT / "runtime"
PATCHED = OUT / "patched" / "whcms-web-hooked"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
DIST_ZIP = CHAL / "handout" / "dist.zip"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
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


def sha256_hex(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def patch_binary() -> None:
    PATCHED.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DIST_ZIP) as zf:
        data = bytearray(zf.read("dist/bin/whcms-web"))
    start = data.find(b"// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT")
    end = data.find(b"// set ENTRYPOINT here because", start)
    if start < 0 or end <= start:
        raise RuntimeError("pkg ENTRYPOINT marker not found")
    inj = b"Module._load('/hook/render_hook.js',null,true);\n"
    if len(inj) > end - start:
        raise RuntimeError("hook injection too long")
    data[start : start + len(inj)] = inj
    data[start + len(inj) : end] = b" " * (end - start - len(inj))
    PATCHED.write_bytes(data)
    PATCHED.chmod(0o755)


def reset_runtime() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    patch_binary()
    for rel in [
        "data/whcms.sqlite",
        "data/admin-note.txt",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
        "run/signer_secret",
    ]:
        dst = RUNTIME / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / rel, dst)
    db = sqlite3.connect(RUNTIME / "data" / "whcms.sqlite")
    try:
        db.execute("update users set password_hash=? where username='reader'", (sha256_hex("readerpw"),))
        db.execute("update users set password_hash=? where username='whale'", (sha256_hex("whalepw"),))
        db.commit()
    finally:
        db.close()


def seed_rows(nonce: str) -> list[dict]:
    payload = f"HOOK_{nonce}_{{{{7*7}}}}_<%= 7*7 %>_${{7*7}}_<script>window.HOOK_{nonce}=1</script>"
    rows = [
        ("hook-title", payload, "body-ok", "whale", "2099-02-01T00:00:00.000Z"),
        ("hook-body", f"body-title-{nonce}", payload, "whale", "2099-02-02T00:00:00.000Z"),
        ("hook-author", f"author-title-{nonce}", "body-ok", payload, "2099-02-03T00:00:00.000Z"),
        ("hook-date", f"date-title-{nonce}", "body-ok", "whale", payload),
    ]
    out = []
    db = sqlite3.connect(RUNTIME / "data" / "whcms.sqlite")
    try:
        cur = db.cursor()
        for label, title, body, author, created_at in rows:
            cur.execute(
                "insert into posts(title, body, public, author, created_at) values(?,?,?,?,?)",
                (title, body, 1, author, created_at),
            )
            out.append({"label": label, "id": cur.lastrowid, "title": title, "body": body, "author": author, "created_at": created_at})
        db.commit()
    finally:
        db.close()
    return out


def start_web(port: int) -> tuple[str, subprocess.Popen[bytes]]:
    name = f"whcms-codex09-hook-{os.getpid()}"
    cmd_script = """
set -euo pipefail
chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms
gosu whcms /app/bin/whcms-web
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
        f"127.0.0.1:{port}:3000",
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
        "-v",
        f"{PATCHED}:/app/bin/whcms-web:ro",
        "-v",
        f"{ATTEMPT}:/hook:ro",
        "-e",
        "WHCMS_RENDER_HOOK_LOG=/app/logs/render_hook_log.jsonl",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        cmd_script,
    ]
    proc = subprocess.Popen(
        cmd,
        stdout=(OUT / "docker.stdout").open("wb"),
        stderr=(OUT / "docker.stderr").open("wb"),
        env=docker_env(),
    )
    return name, proc


def fetch(opener: urllib.request.OpenerDirector, base: str, path: str) -> dict:
    try:
        resp = opener.open(urllib.request.Request(base + path, method="GET"), timeout=5)
    except urllib.error.HTTPError as err:
        resp = err
    body = resp.read().decode("utf-8", "replace")
    return {"path": path, "status": getattr(resp, "code", None), "body": body, "content_type": resp.headers.get("Content-Type")}


def wait_ready(proc: subprocess.Popen[bytes], port: int) -> None:
    base = f"http://127.0.0.1:{port}"
    opener = urllib.request.build_opener(NoRedirect)
    deadline = time.time() + 25
    last = None
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"web exited early rc={proc.returncode}")
        try:
            if fetch(opener, base, "/")["status"] == 200:
                return
        except Exception as exc:
            last = repr(exc)
        time.sleep(0.25)
    raise RuntimeError(f"web not ready: {last}")


def classify(text: str, nonce: str) -> dict:
    return {
        "has_nonce": nonce in text,
        "raw_script": f"<script>window.HOOK_{nonce}=1</script>" in text,
        "escaped_script": html.escape(f"<script>window.HOOK_{nonce}=1</script>") in text,
        "raw_ejs": "<%= 7*7 %>" in text,
        "escaped_ejs": "&lt;%= 7*7 %&gt;" in text,
        "evaluated": "HOOK_" + nonce + "_49_49_49" in text,
    }


def parse_hook_log() -> dict:
    path = RUNTIME / "logs" / "render_hook_log.jsonl"
    events = []
    if path.exists():
        for line in path.read_text(errors="replace").splitlines():
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                events.append({"event": "bad_json", "line": line[:300]})
    interesting = [
        e for e in events
        if e.get("event") != "escape-html" or any(x in e.get("input", "") for x in ["HOOK_", "{{7*7}}", "<%=", "${7*7}", "<script>"])
    ]
    return {
        "event_count": len(events),
        "counts": {name: sum(1 for e in events if e.get("event") == name) for name in sorted({e.get("event") for e in events})},
        "interesting": interesting[:80],
    }


def main() -> int:
    nonce = os.environ.get("WHCMS_RENDER_NONCE") or f"hook{int(time.time())}"
    reset_runtime()
    rows = seed_rows(nonce)
    port = free_port()
    name, proc = start_web(port)
    base = f"http://127.0.0.1:{port}"
    pages = {}
    try:
        wait_ready(proc, port)
        opener = urllib.request.build_opener(NoRedirect)
        pages["/"] = fetch(opener, base, "/")
        for row in rows:
            pages[f"/post/{row['id']}"] = fetch(opener, base, f"/post/{row['id']}")
    finally:
        subprocess.run(["docker", "rm", "-f", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=docker_env())
        if proc.poll() is None:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.send_signal(signal.SIGKILL)
                proc.wait(timeout=3)
    checks = {path: {"status": page["status"], **classify(page["body"], nonce)} for path, page in pages.items()}
    hook_log = parse_hook_log()
    report = {"image": IMAGE, "nonce": nonce, "rows": rows, "checks": checks, "hook_log": hook_log, "pages": pages}
    summary = {
        "nonce": nonce,
        "counts": hook_log["counts"],
        "raw_pages": [p for p, c in checks.items() if c["raw_script"]],
        "evaluated_pages": [p for p, c in checks.items() if c["evaluated"]],
        "escaped_pages": [p for p, c in checks.items() if c["escaped_script"] or c["escaped_ejs"]],
        "interesting_events": len(hook_log["interesting"]),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
