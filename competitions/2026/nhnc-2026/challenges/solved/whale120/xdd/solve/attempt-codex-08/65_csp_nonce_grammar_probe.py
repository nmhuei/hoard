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
JSON_OUT = ROOT / "65_csp_nonce_grammar_probe.json"
TEXT_OUT = ROOT / "65_csp_nonce_grammar_probe.out"
IMAGE = "xdd-codex08:latest"


def case(csp_value: str, attr_value: str | None = None) -> dict:
    if attr_value is None:
        attr_value = csp_value
    return {
        "csp": f"default-src 'none'; script-src 'nonce-{csp_value}'; img-src 'self'",
        "script_attr": f' nonce="{attr_value}"',
        "csp_value": csp_value,
        "attr_value": attr_value,
    }


CASES = {
    "hex32": case("0123456789abcdef0123456789abcdef"),
    "one_char_A": case("A"),
    "one_digit_1": case("1"),
    "two_chars_ab": case("ab"),
    "plain_marker": case("COD3XSS"),
    "url_safe_dash_underscore": case("COD3-XSS_OK"),
    "base64_plus_slash": case("ab+/09=="),
    "padding_equals": case("abcd=="),
    "semicolon_literal": case("abc;def"),
    "amp_literal": case("&"),
    "amp_entity_attr": case("&", "&amp;"),
    "entity_literal_both": case("&amp;", "&amp;"),
}


def run_host() -> int:
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        "xdd-codex08-csp65",
        "-v",
        f"{ROOT}:/work",
        "-w",
        "/work",
        IMAGE,
        "python3",
        "/work/65_csp_nonce_grammar_probe.py",
        "--inside",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=80)
    if p.returncode != 0:
        TEXT_OUT.write_text("# csp nonce grammar probe\nhost docker run failed\n" + p.stdout + "\n" + p.stderr)
        print(TEXT_OUT.read_text())
        return p.returncode
    print(p.stdout, end="")
    if p.stderr:
        print(p.stderr, end="")
    return 0


class Handler(BaseHTTPRequestHandler):
    server_version = "CodexCSP65/1.0"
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
        item = CASES[label]
        body = f"""<!doctype html>
<meta charset="utf-8">
<title>{label}</title>
<script{item['script_attr']}>
new Image().src = "/hit/{label}?t=" + Date.now();
</script>
<p>{label}</p>
""".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Security-Policy", item["csp"])
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_inside() -> int:
    server = ThreadingHTTPServer(("127.0.0.1", 8766), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    firefox = shutil.which("firefox-esr") or shutil.which("firefox")
    results = []
    for label in CASES:
        Handler.hits.clear()
        with tempfile.TemporaryDirectory(prefix="csp65-prof-") as profile:
            cmd = [
                firefox or "firefox-esr",
                "--headless",
                "--new-instance",
                "--no-remote",
                "--profile",
                profile,
                "--screenshot",
                f"/tmp/csp65-{label}.png",
                f"http://127.0.0.1:8766/case/{label}",
            ]
            try:
                p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=10)
                timed_out = False
            except subprocess.TimeoutExpired as exc:
                p = subprocess.CompletedProcess(cmd, 124, stdout=exc.stdout or "", stderr=exc.stderr or "timeout")
                timed_out = True
        time.sleep(0.2)
        item = CASES[label]
        results.append(
            {
                "label": label,
                "hit": label in Handler.hits,
                "hits": list(Handler.hits),
                "returncode": p.returncode,
                "timed_out": timed_out,
                "csp_value": item["csp_value"],
                "attr_value": item["attr_value"],
                "csp": item["csp"],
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
        "# csp nonce grammar probe",
        f"firefox={firefox}",
        "executed_labels=" + json.dumps(summary["executed_labels"]),
        "blocked_labels=" + json.dumps(summary["blocked_labels"]),
    ]
    for r in results:
        lines.append(f"{r['label']}: hit={r['hit']} csp_value={r['csp_value']!r} attr_value={r['attr_value']!r}")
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
