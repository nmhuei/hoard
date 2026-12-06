#!/usr/bin/env python3
import http.client
import json
import os
from pathlib import Path
import shutil
import socket
import sqlite3
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "stored_render_escape_probe"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-render-escape"
WEB_PORT = 18105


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
    cur = db.cursor()
    markers = [
        ("codex-title-script", "<script>window.CODEX_RENDER_TITLE=1</script>", "title-script"),
        ("codex-body-img", "<img src=x onerror=window.CODEX_RENDER_BODY=1>", "body-img"),
        ("codex-body-template", "{{7*7}}<%= 7*7 %>${7*7}", "template-markers"),
    ]
    inserted = []
    for title, body, label in markers:
        cur.execute(
            "insert into posts(title, body, public, author, created_at) values(?,?,?,?,?)",
            (title, body, 1, "whale", "2099-01-01T00:00:00.000Z"),
        )
        inserted.append({"id": cur.lastrowid, "title": title, "body": body, "label": label})
    db.commit()
    db.close()
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass
    return inserted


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


def request(path):
    conn = http.client.HTTPConnection("127.0.0.1", WEB_PORT, timeout=5)
    conn.request("GET", path)
    resp = conn.getresponse()
    data = resp.read()
    conn.close()
    text = data.decode("utf-8", "replace")
    return {"status": resp.status, "headers": dict(resp.getheaders()), "body": text}


def wait_ready():
    for _ in range(80):
        try:
            if request("/")["status"] in (200, 302):
                return True
        except Exception:
            pass
        time.sleep(0.25)
    return False


def classify(text, marker):
    raw = marker in text
    escaped = marker.replace("<", "&lt;").replace(">", "&gt;") in text
    return {"raw": raw, "escaped_simple": escaped, "snippet": text[max(0, text.find("codex") - 80): text.find("codex") + 240] if "codex" in text else ""}


def main():
    if not free_port(WEB_PORT):
        raise SystemExit("chosen local port already in use")
    inserted = reset_runtime()
    proc = start_web()
    result = {"inserted": inserted, "pages": {}}
    try:
        if not wait_ready():
            raise RuntimeError("web not ready")
        pages = {"/": request("/")}
        for row in inserted:
            pages[f"/post/{row['id']}"] = request(f"/post/{row['id']}")
        result["pages"] = pages
        checks = {}
        for path, page in pages.items():
            checks[path] = {
                "status": page["status"],
                "title_script": classify(page["body"], inserted[0]["body"]),
                "body_img": classify(page["body"], inserted[1]["body"]),
                "template_markers_raw": inserted[2]["body"] in page["body"],
                "has_window_marker": "window.CODEX_RENDER" in page["body"],
            }
        result["checks"] = checks
    finally:
        subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "inserted_ids": [row["id"] for row in inserted],
        "raw_marker_pages": [
            path for path, c in result.get("checks", {}).items()
            if c["title_script"]["raw"] or c["body_img"]["raw"] or c["template_markers_raw"]
        ],
        "window_marker_pages": [
            path for path, c in result.get("checks", {}).items() if c["has_window_marker"]
        ],
        "statuses": {path: page["status"] for path, page in result.get("pages", {}).items()},
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
