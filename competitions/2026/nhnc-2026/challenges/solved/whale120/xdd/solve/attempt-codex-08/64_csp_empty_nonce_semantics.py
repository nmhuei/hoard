#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "64_csp_empty_nonce_semantics.json"
TEXT_OUT = ROOT / "64_csp_empty_nonce_semantics.out"
IMAGE = "xdd-codex08:latest"


CASES = {
    "positive_nonce": {
        "csp": "default-src 'none'; script-src 'nonce-abc123'; img-src 'self'",
        "script_attr": ' nonce="abc123"',
    },
    "wrong_nonce": {
        "csp": "default-src 'none'; script-src 'nonce-abc123'; img-src 'self'",
        "script_attr": ' nonce="wrong"',
    },
    "empty_policy_empty_attr": {
        "csp": "default-src 'none'; script-src 'nonce-'; img-src 'self'",
        "script_attr": ' nonce=""',
    },
    "empty_policy_boolean_attr": {
        "csp": "default-src 'none'; script-src 'nonce-'; img-src 'self'",
        "script_attr": " nonce",
    },
    "empty_policy_dash_attr": {
        "csp": "default-src 'none'; script-src 'nonce-'; img-src 'self'",
        "script_attr": ' nonce="-"',
    },
    "empty_policy_no_attr": {
        "csp": "default-src 'none'; script-src 'nonce-'; img-src 'self'",
        "script_attr": "",
    },
}


def run_host() -> int:
    if shutil.which("docker") is None:
        raise RuntimeError("docker not found")
    # Run inside the already-built challenge image because it has the same Firefox ESR family.
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        "xdd-codex08-csp64",
        "-v",
        f"{ROOT}:/work",
        "-w",
        "/work",
        IMAGE,
        "python3",
        "/work/64_csp_empty_nonce_semantics.py",
        "--inside",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60)
    if p.returncode != 0:
        TEXT_OUT.write_text("# csp empty nonce semantics\nhost docker run failed\n" + p.stdout + "\n" + p.stderr)
        print(TEXT_OUT.read_text())
        return p.returncode
    print(p.stdout, end="")
    if p.stderr:
        print(p.stderr, end="")
    return 0


class Handler(BaseHTTPRequestHandler):
    server_version = "CodexCSP64/1.0"
    hits: list[str] = []

    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        if self.path.startswith("/hit/"):
            label = self.path.split("/", 2)[2].split("?", 1)[0]
            self.hits.append(label)
            self.send_response(204)
            self.end_headers()
            return
        if not self.path.startswith("/case/"):
            self.send_response(404)
            self.end_headers()
            return
        label = self.path.split("/", 2)[2].split("?", 1)[0]
        case = CASES[label]
        body = f"""<!doctype html>
<meta charset="utf-8">
<title>{label}</title>
<script{case['script_attr']}>
new Image().src = "/hit/{label}?t=" + Date.now();
</script>
<p>{label}</p>
""".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Security-Policy", case["csp"])
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_inside() -> int:
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    results = []
    firefox = shutil.which("firefox-esr") or shutil.which("firefox")
    for label in CASES:
        Handler.hits.clear()
        with tempfile.TemporaryDirectory(prefix="csp64-prof-") as profile:
            cmd = [
                firefox or "firefox-esr",
                "--headless",
                "--new-instance",
                "--no-remote",
                "--profile",
                profile,
                "--screenshot",
                f"/tmp/csp64-{label}.png",
                f"http://127.0.0.1:8765/case/{label}",
            ]
            try:
                p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=10)
                timed_out = False
            except subprocess.TimeoutExpired as exc:
                p = subprocess.CompletedProcess(cmd, 124, stdout=exc.stdout or "", stderr=exc.stderr or "timeout")
                timed_out = True
        time.sleep(0.2)
        results.append(
            {
                "label": label,
                "csp": CASES[label]["csp"],
                "script_attr": CASES[label]["script_attr"],
                "returncode": p.returncode,
                "timed_out": timed_out,
                "hit": label in Handler.hits,
                "hits": list(Handler.hits),
                "stderr_head": (p.stderr or "")[:500],
            }
        )
    server.shutdown()
    summary = {
        "firefox": firefox,
        "results": results,
        "executed_labels": [r["label"] for r in results if r["hit"]],
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = [
        "# csp empty nonce semantics",
        f"firefox={firefox}",
        "executed_labels=" + json.dumps(summary["executed_labels"]),
    ]
    for r in results:
        lines.append(f"{r['label']}: hit={r['hit']} rc={r['returncode']} attr={r['script_attr']!r} csp={r['csp']!r}")
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inside", action="store_true")
    args = parser.parse_args()
    return run_inside() if args.inside else run_host()


if __name__ == "__main__":
    raise SystemExit(main())
