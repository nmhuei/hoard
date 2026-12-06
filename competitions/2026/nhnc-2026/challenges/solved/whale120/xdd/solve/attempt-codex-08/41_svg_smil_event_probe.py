#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import os
import re
import shlex
import struct
import subprocess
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
    env = dict(os.environ)
    env["APP_PORT"] = os.environ.get("APP_PORT", "28080")
    env["REVIEW_PORT"] = os.environ.get("REVIEW_PORT", "28081")
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    p = subprocess.run(["bash", str(ROOT / "02_build_run_local_stack.sh")], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=180)
    if p.returncode != 0:
        raise RuntimeError(f"stack failed\n{p.stdout[-4000:]}\n{p.stderr[-4000:]}")


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    request = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(request, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(1_000_000)


def raw_name() -> bytes:
    return b"''''" + struct.pack("<H", 0x1800)


def create_raw_note(markup: str, slot: str) -> str:
    body = b"&".join([
        b"name=" + urllib.parse.quote_from_bytes(raw_name()).encode(),
        b"memo=",
        b"slot=codex41-" + urllib.parse.quote(slot).encode(),
    ])
    status, headers, body_bytes = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed {slot}: {status} {loc!r} {body_bytes[:200]!r}")
    return loc + "&" + urllib.parse.urlencode({"carry": markup})


def clear_drop(slot: str) -> None:
    docker_exec("php -r 'require \"/var/www/html/src/common.php\"; @unlink(drop_path(" + json.dumps(slot) + "));'")


def read_drop(slot: str) -> str:
    status, _headers, body = req("/drop.php?" + urllib.parse.urlencode({"slot": slot}))
    if status != 200:
        return f"HTTP {status}"
    text = body.decode("utf-8", "replace")
    m = re.search(r"<pre>(.*?)</pre>", text, re.S | re.I)
    return html.unescape(m.group(1)) if m else ""


def run_firefox(path: str, timeout: int = 8) -> dict:
    url = "http://127.0.0.1:8080" + path
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex41-smil.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex41_smil.png {shlex.quote(url)} \
  >/tmp/codex41_smil.out 2>/tmp/codex41_smil.err || true
sleep 1
cat /tmp/codex41_smil.out /tmp/codex41_smil.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 7)
    return {"returncode": p.returncode, "tail": (p.stdout + p.stderr)[-1000:]}


def handler(slot: str) -> str:
    q = urllib.parse.quote(slot)
    return (
        "fetch('http://127.0.0.1:9100/archive/receipt')"
        ".then(r=>r.text())"
        f".then(t=>fetch('/drop.php?slot={q}',{{method:'POST',body:t}}))"
        f".catch(e=>fetch('/drop.php?slot={q}',{{method:'POST',body:'ERR:'+e.name}}))"
    )


def main() -> int:
    ensure_stack()
    cases = [
        ("animate-onbegin", '<svg xmlns="http://www.w3.org/2000/svg"><rect id="r" width="10" height="10"><animate attributeName="x" from="0" to="1" dur="1s" begin="0s" onbegin="' + html.escape(handler("codex41-animate-onbegin"), quote=True) + '"/></rect></svg>'),
        ("set-onbegin", '<svg xmlns="http://www.w3.org/2000/svg"><rect id="r" width="10" height="10"><set attributeName="x" to="1" begin="0s" onbegin="' + html.escape(handler("codex41-set-onbegin"), quote=True) + '"/></rect></svg>'),
        ("animateMotion-onbegin", '<svg xmlns="http://www.w3.org/2000/svg"><circle r="2"><animateMotion path="M0,0 L1,1" dur="1s" begin="0s" onbegin="' + html.escape(handler("codex41-animatemotion-onbegin"), quote=True) + '"/></circle></svg>'),
        ("animate-onend-fast", '<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10"><animate attributeName="x" from="0" to="1" dur="1ms" begin="0s" onend="' + html.escape(handler("codex41-animate-onend"), quote=True) + '"/></rect></svg>'),
    ]
    results = []
    for label, markup in cases:
        slot = "codex41-" + label.lower().replace("_", "-")
        # Handler slots are explicit above; clear all known slots each round.
        for s in ["codex41-animate-onbegin", "codex41-set-onbegin", "codex41-animatemotion-onbegin", "codex41-animate-onend"]:
            clear_drop(s)
        loc = create_raw_note(markup, label)
        ff = run_firefox(loc)
        after = {s: read_drop(s) for s in ["codex41-animate-onbegin", "codex41-set-onbegin", "codex41-animatemotion-onbegin", "codex41-animate-onend"]}
        results.append({"label": label, "location": loc, "after_slots": after, "firefox": ff})
    hits = {row["label"]: {k: v for k, v in row["after_slots"].items() if v} for row in results}
    report = {"base": BASE, "results": results, "hits": hits}
    (ROOT / "41_svg_smil_event_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# svg smil event probe", f"base={BASE}", "hits=" + json.dumps(hits, sort_keys=True)]
    for row in results:
        lines.append(row["label"] + ": " + json.dumps({k: v for k, v in row["after_slots"].items() if v}, sort_keys=True))
    (ROOT / "41_svg_smil_event_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
