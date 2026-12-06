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
from urllib.parse import quote


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "70_meta_csp_override_probe.json"
TEXT_OUT = ROOT / "70_meta_csp_override_probe.out"
IMAGE = "xdd-codex08:latest"


CASES = {
    "header_nonce_no_meta": {
        "header_csp": "default-src 'none'; script-src 'nonce-A'; img-src 'self'; object-src 'none'",
        "meta_csp": "",
    },
    "header_nonce_meta_data_elem": {
        "header_csp": "default-src 'none'; script-src 'nonce-A'; img-src 'self'; object-src 'none'",
        "meta_csp": "script-src-elem data:; img-src 'self'",
    },
    "header_nonce_meta_unsafe_inline": {
        "header_csp": "default-src 'none'; script-src 'nonce-A'; img-src 'self'; object-src 'none'",
        "meta_csp": "script-src 'unsafe-inline'; img-src 'self'",
    },
    "header_default_none_meta_data_elem": {
        "header_csp": "default-src 'none'; img-src 'self'; object-src 'none'",
        "meta_csp": "script-src-elem data:; img-src 'self'",
    },
    "header_permissive_meta_data_elem": {
        "header_csp": "default-src 'self' data:; script-src-elem data:; img-src 'self'",
        "meta_csp": "script-src-elem data:; img-src 'self'",
    },
    "no_header_meta_data_elem": {
        "header_csp": "",
        "meta_csp": "script-src-elem data:; img-src 'self'",
    },
}


def run_host() -> int:
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        "xdd-codex08-csp70",
        "-v",
        f"{ROOT}:/work",
        "-w",
        "/work",
        IMAGE,
        "python3",
        "/work/70_meta_csp_override_probe.py",
        "--inside",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=90)
    if p.returncode != 0:
        TEXT_OUT.write_text("# meta csp override probe\nhost docker run failed\n" + p.stdout + "\n" + p.stderr)
        print(TEXT_OUT.read_text())
        return p.returncode
    print(p.stdout, end="")
    if p.stderr:
        print(p.stderr, end="")
    return 0


class Handler(BaseHTTPRequestHandler):
    server_version = "CodexCSP70/1.0"
    hits: list[str] = []

    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        if self.path.startswith("/hit/"):
            hit = self.path.split("/", 2)[2].split("?", 1)[0]
            self.hits.append(hit)
            self.send_response(204)
            self.end_headers()
            return
        if not self.path.startswith("/case/"):
            self.send_response(404)
            self.end_headers()
            return
        label = self.path.split("/", 2)[2].split("?", 1)[0]
        case = CASES[label]
        meta = (
            f'<meta http-equiv="Content-Security-Policy" content="{case["meta_csp"]}">\n'
            if case["meta_csp"]
            else ""
        )
        data_js = quote(f"new Image().src='/hit/{label}-data?t='+Date.now()", safe="")
        body = f"""<!doctype html>
<meta charset="utf-8">
{meta}<title>{label}</title>
<script src="data:text/javascript,{data_js}"></script>
<script>
new Image().src = "/hit/{label}-inline?t=" + Date.now();
</script>
<p>{label}</p>
""".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        if case["header_csp"]:
            self.send_header("Content-Security-Policy", case["header_csp"])
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_inside() -> int:
    server = ThreadingHTTPServer(("127.0.0.1", 8770), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    firefox = shutil.which("firefox-esr") or shutil.which("firefox")
    results = []
    for label, case in CASES.items():
        Handler.hits.clear()
        with tempfile.TemporaryDirectory(prefix="csp70-prof-") as profile:
            cmd = [
                firefox or "firefox-esr",
                "--headless",
                "--new-instance",
                "--no-remote",
                "--profile",
                profile,
                "--screenshot",
                f"/tmp/csp70-{label}.png",
                f"http://127.0.0.1:8770/case/{label}",
            ]
            try:
                p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=10)
                timed_out = False
            except subprocess.TimeoutExpired as exc:
                p = subprocess.CompletedProcess(cmd, 124, stdout=exc.stdout or "", stderr=exc.stderr or "timeout")
                timed_out = True
        time.sleep(0.2)
        hits = list(Handler.hits)
        results.append(
            {
                "label": label,
                "hits": hits,
                "data_hit": f"{label}-data" in hits,
                "inline_hit": f"{label}-inline" in hits,
                "returncode": p.returncode,
                "timed_out": timed_out,
                "header_csp": case["header_csp"],
                "meta_csp": case["meta_csp"],
                "stderr_head": (p.stderr or "")[:500],
            }
        )
    server.shutdown()
    summary = {
        "firefox": firefox,
        "results": results,
        "data_exec_labels": [r["label"] for r in results if r["data_hit"]],
        "inline_exec_labels": [r["label"] for r in results if r["inline_hit"]],
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = [
        "# meta csp override probe",
        f"firefox={firefox}",
        "data_exec_labels=" + json.dumps(summary["data_exec_labels"]),
        "inline_exec_labels=" + json.dumps(summary["inline_exec_labels"]),
    ]
    for r in results:
        lines.append(
            f"{r['label']}: data={r['data_hit']} inline={r['inline_hit']} "
            f"header={r['header_csp']!r} meta={r['meta_csp']!r}"
        )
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
