#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import shlex
import socket
import subprocess
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "pkg_runtime_surface_trace"
RUNTIME = OUT / "runtime"
HOOK = ATTEMPT / "pkg_runtime_surface_hook.js"
PATCHED = OUT / "patched"
PATCHED_WEB = PATCHED / "whcms-web-hooked"
PATCHED_SIGNER = PATCHED / "whcms-signer-hooked"
NAME = "whcms-codex09-surface"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
DIST_ZIP = CHAL / "handout" / "dist.zip"


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=docker_env(),
        timeout=timeout,
    )


def rel(p: Path) -> str:
    return str(p.relative_to(CHAL))


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def http_request(method: str, url: str, body: bytes | str | None = None, headers: dict | None = None, timeout: int = 8) -> dict:
    data = body.encode() if isinstance(body, str) else body
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            return {
                "status": resp.status,
                "headers": dict(resp.headers),
                "body_len": len(raw),
                "body_sample": raw[:500].decode("utf-8", "replace"),
            }
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        return {
            "status": exc.code,
            "headers": dict(exc.headers),
            "body_len": len(raw),
            "body_sample": raw[:500].decode("utf-8", "replace"),
        }
    except Exception as exc:
        return {"error": repr(exc)}


def prepare() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    PATCHED.mkdir(parents=True)
    RUNTIME.mkdir()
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
    patch_pkg_binary("dist/bin/whcms-web", PATCHED_WEB)
    patch_pkg_binary("dist/bin/whcms-signer", PATCHED_SIGNER)


def patch_pkg_binary(zip_member: str, dst: Path) -> None:
    with zipfile.ZipFile(DIST_ZIP) as zf:
        data = bytearray(zf.read(zip_member))
    start = data.find(b"// /////////////////////////////////////////////////////////////////\n// ENTRYPOINT")
    end = data.find(b"// set ENTRYPOINT here because", start)
    if start < 0 or end <= start:
        raise RuntimeError(f"pkg ENTRYPOINT marker not found in {zip_member}")
    inj = b"Module._load('/hook/pkg_runtime_surface_hook.js',null,true);\n"
    if len(inj) > end - start:
        raise RuntimeError(f"hook injection too long for {zip_member}")
    data[start : start + len(inj)] = inj
    data[start + len(inj) : end] = b" " * (end - start - len(inj))
    dst.write_bytes(data)
    dst.chmod(0o755)


def start_stack(port: int) -> subprocess.Popen:
    # The pkg binaries need the challenge Debian/trixie image because their native
    # sqlite addon requires newer glibc than the generic toolbox image. The app
    # still executes only inside Docker, never on the host.
    script = f"""
set -euo pipefail
printf '%s\\n' 'NHNC{{ROUTE_TRACE_LOCAL}}' >/flag.txt
chown root:root /flag.txt
chmod 0400 /flag.txt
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
CODEX09_TRACE_LABEL=signer CODEX09_TRACE_LOG=/app/logs/signer_trace.jsonl gosu whcms /app/bin/whcms-signer >/work/{rel(OUT / 'signer.stdout')} 2>/work/{rel(OUT / 'signer.stderr')} &
gosu whcms /app/bin/whws >/work/{rel(OUT / 'whws.stdout')} 2>/work/{rel(OUT / 'whws.stderr')} &
CODEX09_TRACE_LABEL=web CODEX09_TRACE_LOG=/app/logs/web_trace.jsonl gosu whcms /app/bin/whcms-web >/work/{rel(OUT / 'web.stdout')} 2>/work/{rel(OUT / 'web.stderr')} &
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
        "-v",
        f"{PATCHED_WEB}:/app/bin/whcms-web:ro",
        "-v",
        f"{PATCHED_SIGNER}:/app/bin/whcms-signer:ro",
        "-v",
        f"{ATTEMPT}:/hook:ro",
        "--platform",
        "linux/amd64",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        script,
    ]
    return subprocess.Popen(
        cmd,
        stdout=(OUT / "docker.stdout").open("wb"),
        stderr=(OUT / "docker.stderr").open("wb"),
        env=docker_env(),
    )


def wait_ready(proc: subprocess.Popen, port: int, timeout: int = 80) -> None:
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"container exited before readiness: rc={proc.returncode}")
        resp = http_request("GET", f"http://127.0.0.1:{port}/", timeout=2)
        if resp.get("status") == 200:
            return
        last = resp
        time.sleep(0.3)
    raise RuntimeError(f"web not ready: {last}")


def docker_raw_http(method: str, path: str, data: str | None = None, header: str | None = None) -> dict:
    body = data or ""
    content_type = "application/octet-stream"
    if header and ":" in header:
        content_type = header.split(":", 1)[1].strip()
    request_line = method + " " + path + " HTTP/1.1\r\n"
    content_type_line = "Content-Type: " + content_type + "\r\n"
    content_length_line = "Content-Length: " + str(len(body.encode())) + "\r\n"
    if body:
        req = (
            f'printf "%s" {shlex.quote(request_line)}; '
            f'printf "%s" "Host: 127.0.0.1:9100\\r\\n"; '
            f'printf "%s" {shlex.quote(content_type_line)}; '
            f'printf "%s" {shlex.quote(content_length_line)}; '
            f'printf "%s" "Connection: close\\r\\n\\r\\n"; '
            f'printf "%s" {shlex.quote(body)}; '
        )
    else:
        req = (
            f'printf "%s" {shlex.quote(request_line)}; '
            f'printf "%s" "Host: 127.0.0.1:9100\\r\\n"; '
            f'printf "%s" "Connection: close\\r\\n\\r\\n"; '
        )
    script = f"set -e; exec 3<>/dev/tcp/127.0.0.1/9100; {{ {req} }} >&3; timeout 1 cat <&3 || true"
    cmd = ["docker", "exec", NAME, "bash", "-lc", script]
    cp = run(cmd, timeout=4)
    return {
        "returncode": cp.returncode,
        "stdout_sample": cp.stdout[:1200],
        "stderr": cp.stderr[:1200],
    }


def parse_jsonl(path: Path) -> list[dict]:
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(errors="replace").splitlines():
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            rows.append({"parse_error": line[:500]})
    return rows


def summarize_events(rows: list[dict]) -> dict:
    counts: dict[str, int] = {}
    route_rows = []
    static_rows = []
    risky_rows = []
    for row in rows:
        event = str(row.get("event"))
        counts[event] = counts.get(event, 0) + 1
        if event == "express.route":
            route_rows.append({k: row.get(k) for k in ["label", "proto", "method", "path", "args"]})
        if event == "express.static":
            static_rows.append({k: row.get(k) for k in ["label", "root", "options"]})
        if event.startswith("child_process") or event in {"global.fetch", "http.request", "https.request", "net.Socket.connect"}:
            risky_rows.append(row)
    return {
        "event_counts": counts,
        "routes": route_rows,
        "static_roots": static_rows,
        "network_or_child_process": risky_rows[:200],
    }


def main() -> int:
    prepare()
    port = free_port()
    proc = start_stack(port)
    try:
        wait_ready(proc, port)
        base = f"http://127.0.0.1:{port}"
        web_cases = []
        candidate_paths = [
            "/",
            "/post/1",
            "/login",
            "/dashboard",
            "/public-key",
            "/assets/realtime.js",
            "/health",
            "/debug",
            "/debug/routes",
            "/api",
            "/api/debug",
            "/api/sign-token",
            "/sign-token",
            "/readflag",
            "/flag",
            "/flag.txt",
            "/download",
            "/file",
            "/preview",
            "/render",
            "/process",
            "/ws",
        ]
        for path in candidate_paths:
            for method in (["GET", "POST"] if path not in {"/", "/post/1", "/login", "/public-key", "/assets/realtime.js"} else ["GET"]):
                body = '{"username":"whale","role":"admin"}' if method == "POST" else None
                web_cases.append(
                    {
                        "method": method,
                        "path": path,
                        "response": http_request(method, base + path, body=body, headers={"Content-Type": "application/json"} if body else None),
                    }
                )

        signer_paths = [
            "/",
            "/health",
            "/debug",
            "/debug/routes",
            "/public-key",
            "/sign-token",
            "/api/sign-token",
            "/readflag",
            "/flag",
            "/flag.txt",
        ]
        signer_cases = []
        for path in signer_paths:
            signer_cases.append({"method": "GET", "path": path, "response": docker_raw_http("GET", path)})
            signer_cases.append(
                {
                    "method": "POST",
                    "path": path,
                    "response": docker_raw_http(
                        "POST",
                        path,
                        data='{"username":"whale","role":"admin"}',
                        header="Content-Type: application/json",
                    ),
                }
            )
        time.sleep(1)
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()

    web_trace = parse_jsonl(RUNTIME / "logs" / "web_trace.jsonl")
    signer_trace = parse_jsonl(RUNTIME / "logs" / "signer_trace.jsonl")
    web_summary = summarize_events(web_trace)
    signer_summary = summarize_events(signer_trace)
    report = {
        "web_cases": web_cases,
        "signer_cases": signer_cases,
        "web_trace": web_trace,
        "signer_trace": signer_trace,
        "web_summary": web_summary,
        "signer_summary": signer_summary,
    }
    flag_like = []
    for family, cases in [("web", web_cases), ("signer", signer_cases)]:
        for case in cases:
            sample = json.dumps(case.get("response", {}))
            if "NHNC{" in sample or "ROUTE_TRACE_LOCAL" in sample or "local-test-flag" in sample:
                flag_like.append({"family": family, **case})
    summary = {
        "port": port,
        "web_case_count": len(web_cases),
        "signer_case_count": len(signer_cases),
        "flag_like_count": len(flag_like),
        "web_routes": web_summary["routes"],
        "signer_routes": signer_summary["routes"],
        "web_static_roots": web_summary["static_roots"],
        "signer_static_roots": signer_summary["static_roots"],
        "web_event_counts": web_summary["event_counts"],
        "signer_event_counts": signer_summary["event_counts"],
        "web_statuses": {f"{c['method']} {c['path']}": c["response"].get("status", c["response"].get("error")) for c in web_cases},
        "signer_status_lines": {
            f"{c['method']} {c['path']}": c["response"]["stdout_sample"].splitlines()[0] if c["response"].get("stdout_sample") else c["response"].get("stderr")
            for c in signer_cases
        },
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
