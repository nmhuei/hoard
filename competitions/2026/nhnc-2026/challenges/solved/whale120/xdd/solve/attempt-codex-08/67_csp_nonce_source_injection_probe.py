#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "67_csp_nonce_source_injection_probe.json"
TEXT_OUT = ROOT / "67_csp_nonce_source_injection_probe.out"
IMAGE = "xdd-codex08:latest"


def templated(payload: str) -> str:
    return (
        "default-src 'none'; "
        f"script-src 'nonce-{payload}'; "
        "img-src 'self'; connect-src 'self'; base-uri 'none'; object-src 'none'"
    )


CASES = {
    "baseline_nonce_only": templated("A"),
    "same_directive_unsafe_inline": templated("A' 'unsafe-inline"),
    "semicolon_duplicate_script_src": templated("A'; script-src 'unsafe-inline"),
    "semicolon_script_src_elem": templated("A'; script-src-elem 'unsafe-inline"),
    "semicolon_default_src": templated("A'; default-src 'self' 'unsafe-inline"),
    "semicolon_no_quote": templated("A; script-src-elem 'unsafe-inline"),
    "literal_unsafe_no_nonce": "default-src 'none'; script-src 'unsafe-inline'; img-src 'self'",
}


def run_host() -> int:
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        "xdd-codex08-csp67",
        "-v",
        f"{ROOT}:/work",
        "-w",
        "/work",
        IMAGE,
        "python3",
        "/work/67_csp_nonce_source_injection_probe.py",
        "--inside",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=80)
    if p.returncode != 0:
        TEXT_OUT.write_text("# csp nonce source injection probe\nhost docker run failed\n" + p.stdout + "\n" + p.stderr)
        print(TEXT_OUT.read_text())
        return p.returncode
    print(p.stdout, end="")
    if p.stderr:
        print(p.stderr, end="")
    return 0


class Handler(BaseHTTPRequestHandler):
    server_version = "CodexCSP67/1.0"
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
        body = f"""<!doctype html>
<meta charset="utf-8">
<title>{label}</title>
<script>
new Image().src = "/hit/{label}?t=" + Date.now();
</script>
<p>{label}</p>
""".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Security-Policy", CASES[label])
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_inside() -> int:
    server = ThreadingHTTPServer(("127.0.0.1", 8767), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    firefox = shutil.which("firefox-esr") or shutil.which("firefox")
    results = []
    for label, csp in CASES.items():
        Handler.hits.clear()
        with tempfile.TemporaryDirectory(prefix="csp67-prof-") as profile:
            cmd = [
                firefox or "firefox-esr",
                "--headless",
                "--new-instance",
                "--no-remote",
                "--profile",
                profile,
                "--screenshot",
                f"/tmp/csp67-{label}.png",
                f"http://127.0.0.1:8767/case/{label}",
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
                "hit": label in Handler.hits,
                "hits": list(Handler.hits),
                "returncode": p.returncode,
                "timed_out": timed_out,
                "csp": csp,
                "stderr_head": (p.stderr or "")[:500],
            }
        )
    server.shutdown()
    summary = {
        "firefox": firefox,
        "results": results,
        "executed_labels": [r["label"] for r in results if r["hit"]],
        "blocked_labels": [r["label"] for r in results if not r["hit"]],
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = [
        "# csp nonce source injection probe",
        f"firefox={firefox}",
        "executed_labels=" + json.dumps(summary["executed_labels"]),
        "blocked_labels=" + json.dumps(summary["blocked_labels"]),
    ]
    for r in results:
        lines.append(f"{r['label']}: hit={r['hit']} csp={r['csp']!r}")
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
