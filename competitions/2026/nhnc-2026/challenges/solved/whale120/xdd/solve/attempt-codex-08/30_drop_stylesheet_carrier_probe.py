#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import shlex
import struct
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '28080')}"
CONTAINER = "xdd-codex08-local"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, **kwargs)


def docker_exec(script: str, timeout: int = 30) -> subprocess.CompletedProcess[str]:
    return run(["docker", "exec", CONTAINER, "bash", "-lc", script], timeout=timeout)


def ensure_stack() -> None:
    ps = run(["docker", "ps", "--filter", f"name=^{CONTAINER}$", "--format", "{{.Names}}"], timeout=10)
    if CONTAINER in ps.stdout.splitlines():
        return
    starter = ROOT / "02_build_run_local_stack.sh"
    env = dict(os.environ)
    env["APP_PORT"] = os.environ.get("APP_PORT", "28080")
    env["REVIEW_PORT"] = os.environ.get("REVIEW_PORT", "28081")
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    p = subprocess.run(["bash", str(starter)], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=180)
    if p.returncode != 0:
        raise RuntimeError(f"local stack failed\nSTDOUT:\n{p.stdout[-4000:]}\nSTDERR:\n{p.stderr[-4000:]}")


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    request = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(request, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(1_000_000)


def raw_name(target: int = 0x1800) -> bytes:
    return b"''''" + struct.pack("<H", target)


def form(body: dict[str, bytes | str]) -> bytes:
    parts: list[bytes] = []
    for key, value in body.items():
        raw = value if isinstance(value, bytes) else value.encode()
        parts.append(key.encode() + b"=" + urllib.parse.quote_from_bytes(raw).encode())
    return b"&".join(parts)


def create_raw_note(markup: str, slot: str) -> str:
    status, headers, body = req(
        "/draft.php",
        form({"name": raw_name(), "memo": b"", "slot": slot}),
        {"Content-Type": "application/x-www-form-urlencoded"},
    )
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed {slot}: status={status} loc={loc!r} body={body[:200]!r}")
    return loc + "&" + urllib.parse.urlencode({"carry": markup})


def post_drop(slot: str, body: str) -> dict:
    status, headers, response = req(
        "/drop.php?" + urllib.parse.urlencode({"slot": slot}),
        body.encode(),
        {"Content-Type": "text/css; charset=utf-8"},
    )
    return {"status": status, "headers": headers, "body": response.decode("utf-8", "replace")[:200]}


def apache_log_tail() -> str:
    p = run(["docker", "logs", "--tail", "350", CONTAINER], timeout=20)
    return p.stdout + p.stderr


def clear_apache_log() -> None:
    # The image logs Apache access lines to the Docker log stream, not a normal
    # seekable file. Markers are unique per run, so no truncation is needed.
    return None


def run_firefox(path: str, timeout: int = 10) -> dict:
    url = "http://127.0.0.1:8080" + path
    script = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex30-dropcss.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex30_dropcss.png {shlex.quote(url)} \
  >/tmp/codex30_dropcss.out 2>/tmp/codex30_dropcss.err || true
sleep 1
cat /tmp/codex30_dropcss.out /tmp/codex30_dropcss.err || true
rm -rf "$profile"
"""
    p = docker_exec(script, timeout=timeout + 8)
    return {"returncode": p.returncode, "stdout_tail": p.stdout[-1000:], "stderr_tail": p.stderr[-1000:]}


def main() -> int:
    ensure_stack()
    marker = "codex30" + str(int(time.time()))
    css_slot = marker + "-css"
    import_marker = marker + "-import"
    image_marker = marker + "-image"
    css = (
        f'@import url("/assets/app.css?{import_marker}");\n'
        f'body{{background-image:url("/drop.php?slot={image_marker}")}}\n'
    )
    store = post_drop(css_slot, css)
    status, headers, css_body = req("/drop.php?" + urllib.parse.urlencode({"slot": css_slot}))
    direct = {
        "status": status,
        "content_type": headers.get("Content-Type", ""),
        "xcto": headers.get("X-Content-Type-Options", ""),
        "csp": headers.get("Content-Security-Policy", ""),
        "body_has_css": import_marker in css_body.decode("utf-8", "replace"),
        "body_prefix": css_body.decode("utf-8", "replace")[:500],
    }

    link_markup = f'<link rel="stylesheet" type="text/css" href="/drop.php?slot={urllib.parse.quote(css_slot)}">'
    carrier = create_raw_note(link_markup, marker + "-carrier")
    clear_apache_log()
    ff = run_firefox(carrier)
    log = apache_log_tail()
    parsed_markers = sorted(set(re.findall(rf"{re.escape(marker)}-[A-Za-z0-9_-]+", log)))
    report = {
        "base": BASE,
        "marker": marker,
        "css_slot": css_slot,
        "carrier": carrier,
        "stored_css": css,
        "store_response": store,
        "direct_drop_css_response": direct,
        "firefox": ff,
        "apache_log_tail": log,
        "parsed_markers": parsed_markers,
        "stylesheet_was_requested": css_slot in log,
        "css_import_fired": import_marker in log,
        "css_image_fired": image_marker in log,
    }
    (ROOT / "30_drop_stylesheet_carrier_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = [
        "# drop stylesheet carrier probe",
        f"base={BASE}",
        f"marker={marker}",
        f"carrier={carrier}",
        f"direct_content_type={direct['content_type']!r} xcto={direct['xcto']!r} body_has_css={direct['body_has_css']}",
        f"stylesheet_was_requested={report['stylesheet_was_requested']}",
        f"css_import_fired={report['css_import_fired']}",
        f"css_image_fired={report['css_image_fired']}",
        "parsed_markers=" + json.dumps(parsed_markers),
    ]
    (ROOT / "30_drop_stylesheet_carrier_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
