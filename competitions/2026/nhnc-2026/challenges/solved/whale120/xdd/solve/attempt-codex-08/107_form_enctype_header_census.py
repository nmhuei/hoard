#!/usr/bin/env python3
from __future__ import annotations

import html
import http.server
import json
import os
import queue
import re
import socket
import subprocess
import threading
import time
import urllib.parse
from pathlib import Path


ROOT = Path(__file__).resolve().parent
APP_PORT = int(os.environ.get("APP_PORT", "28080"))
REVIEW_PORT = int(os.environ.get("REVIEW_PORT", "28081"))
CONTAINER = "xdd-codex08-local"
OUT_JSON = ROOT / "107_form_enctype_header_census.json"
OUT_TXT = ROOT / "107_form_enctype_header_census.out"


def run(cmd, *, env=None, timeout=60):
    return subprocess.run(
        cmd,
        cwd=ROOT,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
    )


def docker_running(name: str) -> bool:
    p = run(["docker", "inspect", "-f", "{{.State.Running}}", name], timeout=15)
    return p.returncode == 0 and p.stdout.strip() == "true"


def wait_app(timeout_s=20) -> bool:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", APP_PORT), timeout=2) as s:
                s.sendall(b"GET / HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
                if b"HTTP/" in s.recv(64):
                    return True
        except Exception:
            time.sleep(0.25)
    return False


def ensure_stack() -> dict:
    preexisting = docker_running(CONTAINER)
    if preexisting and wait_app(3):
        return {"started": False, "preexisting": True, "build_output": "already running"}
    env = os.environ.copy()
    env["APP_PORT"] = str(APP_PORT)
    env["REVIEW_PORT"] = str(REVIEW_PORT)
    p = run(["bash", "02_build_run_local_stack.sh"], env=env, timeout=180)
    return {"started": p.returncode == 0 and wait_app(10), "preexisting": preexisting, "build_rc": p.returncode, "build_output": p.stdout[-4000:]}


def cleanup_stack(stack: dict) -> None:
    if stack.get("started") and not stack.get("preexisting"):
        run(["docker", "rm", "-f", CONTAINER], timeout=20)


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("0.0.0.0", 0))
        return int(s.getsockname()[1])


def cases() -> list[dict]:
    values = [
        ("default", None, None),
        ("urlencoded", "application/x-www-form-urlencoded", None),
        ("multipart", "multipart/form-data", None),
        ("multipart_trailing_space", "multipart/form-data ", None),
        ("multipart_upper", "MULTIPART/FORM-DATA", None),
        ("multipart_semicolon", "multipart/form-data;", None),
        ("multipart_empty_boundary", "multipart/form-data; boundary=", None),
        ("multipart_named_boundary", "multipart/form-data; boundary=codex107", None),
        ("multipart_quoted_boundary", 'multipart/form-data; boundary="codex107"', None),
        ("text_plain", "text/plain", None),
        ("text_plain_param", "text/plain; charset=x-codex", None),
        ("json_invalid", "application/json", None),
        ("submitter_formenctype_multipart_param", None, "multipart/form-data; boundary=codex107"),
        ("submitter_formenctype_empty_boundary", None, "multipart/form-data; boundary="),
        ("submitter_formenctype_text_param", None, "text/plain; charset=x-codex"),
    ]
    return [{"label": label, "form_enctype": form, "button_formenctype": button} for label, form, button in values]


class CaptureHandler(http.server.BaseHTTPRequestHandler):
    server_version = "Codex107/1.0"

    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/ping":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"pong")
            return
        if parsed.path.startswith("/case/"):
            label = urllib.parse.unquote(parsed.path.split("/", 2)[2])
            case = self.server.case_by_label.get(label)  # type: ignore[attr-defined]
            if not case:
                self.send_response(404)
                self.end_headers()
                return
            form_enctype = "" if case["form_enctype"] is None else f' enctype="{html.escape(case["form_enctype"], quote=True)}"'
            button_formenctype = "" if case["button_formenctype"] is None else f' formenctype="{html.escape(case["button_formenctype"], quote=True)}"'
            page = f"""<!doctype html>
<meta charset=utf-8>
<title>{html.escape(label)}</title>
<form id=f method=post action="/sink/{urllib.parse.quote(label)}"{form_enctype}>
  <input name=field value="{html.escape(label, quote=True)}">
  <button id=b type=submit{button_formenctype}>go</button>
</form>
<script>
setTimeout(() => document.getElementById('b').click(), 120);
</script>
"""
            body = page.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        label = urllib.parse.unquote(parsed.path.split("/", 2)[2]) if parsed.path.startswith("/sink/") else "unknown"
        length = int(self.headers.get("Content-Length") or "0")
        body = self.rfile.read(min(length, 200000))
        row = {
            "label": label,
            "path": self.path,
            "headers": {k.lower(): v for k, v in self.headers.items()},
            "body_len": len(body),
            "body_prefix": body[:300].decode("latin1", "replace"),
        }
        self.server.events.put(row)  # type: ignore[attr-defined]
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ok")


def start_server(case_list: list[dict]) -> tuple[http.server.ThreadingHTTPServer, int, queue.Queue]:
    port = free_port()
    events: queue.Queue = queue.Queue()
    server = http.server.ThreadingHTTPServer(("0.0.0.0", port), CaptureHandler)
    server.case_by_label = {c["label"]: c for c in case_list}  # type: ignore[attr-defined]
    server.events = events  # type: ignore[attr-defined]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port, events


def container_get(url: str) -> bool:
    code = (
        "python3 - <<'PY'\n"
        "import sys, urllib.request\n"
        f"url={url!r}\n"
        "try:\n"
        "    data=urllib.request.urlopen(url, timeout=3).read(20)\n"
        "    print(data.decode('latin1','replace'))\n"
        "except Exception as e:\n"
        "    print(type(e).__name__+': '+str(e))\n"
        "    sys.exit(1)\n"
        "PY"
    )
    p = run(["docker", "exec", CONTAINER, "bash", "-lc", code], timeout=8)
    return p.returncode == 0 and "pong" in p.stdout


def choose_host(port: int) -> str:
    candidates = ["host.docker.internal", "host.lima.internal", "192.168.5.2", "172.17.0.1"]
    for host in candidates:
        if container_get(f"http://{host}:{port}/ping"):
            return host
    return ""


def run_firefox(url: str, label: str) -> dict:
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", label)
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex107.XXXXXX)"
timeout 8s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex107_{safe}.png {shlex_quote(url)} >/tmp/codex107_{safe}.out 2>/tmp/codex107_{safe}.err || true
cat /tmp/codex107_{safe}.out /tmp/codex107_{safe}.err || true
rm -rf "$profile"
"""
    p = run(["docker", "exec", CONTAINER, "bash", "-lc", cmd], timeout=14)
    return {"returncode": p.returncode, "stdout_tail": p.stdout[-1000:]}


def shlex_quote(value: str) -> str:
    return "'" + value.replace("'", "'\"'\"'") + "'"


def main() -> int:
    stack = ensure_stack()
    report: dict = {"approach": "Firefox ESR form enctype/formenctype request-header census", "stack": stack, "cases": []}
    server = None
    try:
        if not docker_running(CONTAINER):
            raise RuntimeError("container not running")
        case_list = cases()
        server, port, events = start_server(case_list)
        host = choose_host(port)
        report["server_port"] = port
        report["container_host"] = host
        if not host:
            raise RuntimeError("container could not reach host capture server")
        for case in case_list:
            url = f"http://{host}:{port}/case/{urllib.parse.quote(case['label'])}"
            ff = run_firefox(url, case["label"])
            got = None
            deadline = time.time() + 4
            while time.time() < deadline:
                try:
                    ev = events.get(timeout=0.5)
                    if ev.get("label") == case["label"]:
                        got = ev
                        break
                except queue.Empty:
                    pass
            content_type = (got or {}).get("headers", {}).get("content-type", "")
            row = {
                **case,
                "url": url,
                "firefox": ff,
                "event": got,
                "content_type": content_type,
                "is_multipart": content_type.lower().startswith("multipart/form-data"),
                "has_boundary": "boundary=" in content_type.lower(),
                "missing_boundary_multipart": content_type.lower().startswith("multipart/form-data") and "boundary=" not in content_type.lower(),
            }
            report["cases"].append(row)
    except Exception as exc:
        report["exception"] = {"type": type(exc).__name__, "message": str(exc)}
    finally:
        if server is not None:
            server.shutdown()
        cleanup_stack(stack)
    report["summary"] = {
        "submitted_count": sum(1 for c in report.get("cases", []) if c.get("event")),
        "missing_boundary_labels": [c["label"] for c in report.get("cases", []) if c.get("missing_boundary_multipart")],
        "multipart_labels": [c["label"] for c in report.get("cases", []) if c.get("is_multipart")],
        "no_event_labels": [c["label"] for c in report.get("cases", []) if not c.get("event")],
        "exception": report.get("exception"),
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        "# Firefox form enctype header census",
        f"container_host={report.get('container_host')} port={report.get('server_port')}",
        "summary=" + json.dumps(report["summary"], sort_keys=True),
    ]
    for c in report.get("cases", []):
        lines.append(f"{c['label']}: content_type={c.get('content_type')!r} missing_boundary={c.get('missing_boundary_multipart')} body_prefix={(c.get('event') or {}).get('body_prefix','')[:80]!r}")
    OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT_TXT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
