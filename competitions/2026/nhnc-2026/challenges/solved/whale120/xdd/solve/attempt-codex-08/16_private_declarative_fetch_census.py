#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shlex
import struct
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '18080')}"
CONTAINER = "xdd-codex08-local"
LOG_PATH = "/tmp/codex08_private_hits.log"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    r = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(r, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(1_000_000)


def docker_exec(script: str, timeout: int = 30) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["docker", "exec", CONTAINER, "bash", "-lc", script],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def install_private_logger() -> None:
    pre = docker_exec(
        "grep -q codex08_private_logger_body /opt/private_service/service.py "
        "&& python3 -c \"import socket; s=socket.socket(); s.settimeout(0.5); s.connect(('127.0.0.1',9100)); s.close()\""
    )
    if pre.returncode == 0:
        return
    logger_py = r"""from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
LOG = "/tmp/codex08_private_hits.log"
class H(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args): pass
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", self.headers.get("Origin", "*"))
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.end_headers()
    def do_GET(self):
        with open(LOG, "a") as f:
            f.write(f"{self.command} {self.path} Origin={self.headers.get('Origin','')} Dest={self.headers.get('Sec-Fetch-Dest','')} Mode={self.headers.get('Sec-Fetch-Mode','')}\\n")
        body = b"NHNC{codex08_private_logger_body}"
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", self.headers.get("Origin", "*"))
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)
ThreadingHTTPServer(("127.0.0.1", 9100), H).serve_forever()
"""
    cmd = (
        "cat > /opt/private_service/service.py <<'EOF_C16'\n"
        + logger_py
        + "\nEOF_C16\n"
        f": > {shlex.quote(LOG_PATH)}\n"
        "python3 - <<'PY'\n"
        "import os, signal\n"
        "for pid in os.listdir('/proc'):\n"
        "    if not pid.isdigit() or int(pid) == os.getpid():\n"
        "        continue\n"
        "    try:\n"
        "        cmd = open(f'/proc/{pid}/cmdline', 'rb').read().replace(b'\\0', b' ')\n"
        "    except OSError:\n"
        "        continue\n"
        "    if b'python3 /opt/private_service/service.py' in cmd:\n"
        "        os.kill(int(pid), signal.SIGTERM)\n"
        "PY\n"
        "for i in $(seq 1 50); do python3 -c \"import socket; s=socket.socket(); s.settimeout(0.2); s.connect(('127.0.0.1',9100)); s.close()\" && exit 0 || true; sleep 0.2; done\n"
        "cat /tmp/codex08_private_logger.err 2>/dev/null || true\n"
        "exit 1\n"
    )
    p = docker_exec(cmd, timeout=12)
    if p.returncode != 0:
        check = docker_exec("python3 -c \"import socket; s=socket.socket(); s.settimeout(0.5); s.connect(('127.0.0.1',9100)); s.close()\"")
        if check.returncode != 0:
            raise RuntimeError(f"private logger install failed stdout={p.stdout!r} stderr={p.stderr!r}")


def clear_hits() -> None:
    docker_exec(f": > {shlex.quote(LOG_PATH)}")


def read_hits() -> list[str]:
    p = docker_exec(f"cat {shlex.quote(LOG_PATH)} || true")
    return [line for line in p.stdout.splitlines() if line.strip()]


def create_raw_carry_view(markup: str, label: str) -> str:
    name = b"''''" + struct.pack("<H", 0x1800)
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name).encode(),
            b"memo=",
            b"slot=codex08-private-" + urllib.parse.quote(label).encode(),
        ]
    )
    status, headers, _ = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed label={label} status={status} loc={loc!r}")
    return loc + "&" + urllib.parse.urlencode({"carry": markup})


def run_firefox_internal(path: str, timeout: int = 8) -> str:
    url = "http://127.0.0.1:8080" + path
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex08-private-fetch.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex08_private_fetch.png {shlex.quote(url)} \
  >/tmp/codex08_private_fetch.out 2>/tmp/codex08_private_fetch.err || true
sleep 0.4
cat /tmp/codex08_private_fetch.out /tmp/codex08_private_fetch.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 5)
    return p.stdout + p.stderr


def tag_cases() -> list[tuple[str, str]]:
    p = "http://127.0.0.1:9100/archive/receipt"
    return [
        ("img-src", f'<img src="{p}?case=img">'),
        ("img-srcset", f'<img srcset="{p}?case=srcset1 1x, {p}?case=srcset2 2x">'),
        ("picture-source", f'<picture><source srcset="{p}?case=picture"><img src="{p}?case=picture-fallback"></picture>'),
        ("input-image", f'<input type="image" src="{p}?case=inputimage">'),
        ("svg-image", f'<svg width="10" height="10"><image href="{p}?case=svgimage" width="10" height="10"/></svg>'),
        ("table-background", f'<table background="{p}?case=tablebg"><tr><td>x</td></tr></table>'),
        ("link-preload-image", f'<link rel="preload" as="image" href="{p}?case=preloadimage">'),
        ("link-preload-fetch", f'<link rel="preload" as="fetch" href="{p}?case=preloadfetch" crossorigin>'),
        ("video-poster", f'<video poster="{p}?case=poster"></video>'),
        ("iframe-src", f'<iframe src="{p}?case=iframe"></iframe>'),
        ("object-data", f'<object data="{p}?case=object"></object>'),
        ("embed-src", f'<embed src="{p}?case=embed">'),
        ("meta-refresh", f'<meta http-equiv="refresh" content="0;url={p}?case=metarefresh">'),
    ]


def main() -> int:
    install_private_logger()
    results = []
    for label, markup in tag_cases():
        clear_hits()
        loc = create_raw_carry_view(markup, label)
        ff_tail = run_firefox_internal(loc)[-800:]
        hits = read_hits()
        results.append({"label": label, "markup": markup, "location": loc, "hits": hits, "firefox_tail": ff_tail})
    report = {
        "base": BASE,
        "results": results,
        "hit_labels": [r["label"] for r in results if r["hits"]],
        "no_hit_labels": [r["label"] for r in results if not r["hits"]],
    }
    (ROOT / "16_private_declarative_fetch_census.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# private declarative fetch census", f"base={BASE}"]
    for r in results:
        lines.append(f"{r['label']}: hits={r['hits']}")
    lines.append("hit_labels=" + json.dumps(report["hit_labels"]))
    (ROOT / "16_private_declarative_fetch_census.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
