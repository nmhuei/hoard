#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import os
import re
import shlex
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


def post_drop(slot: str, body: bytes) -> dict:
    status, headers, resp = req(
        "/drop.php?" + urllib.parse.urlencode({"slot": slot}),
        body,
        {"Content-Type": "application/octet-stream"},
    )
    return {"status": status, "content_type": headers.get("Content-Type", ""), "body": resp.decode("utf-8", "replace")[:200]}


def read_drop(slot: str) -> dict:
    status, headers, body = req("/drop.php?" + urllib.parse.urlencode({"slot": slot}))
    text = body.decode("utf-8", "replace")
    m = re.search(r"<pre>(.*?)</pre>", text, re.S | re.I)
    pre = html.unescape(m.group(1)) if m else ""
    pre_raw = m.group(1) if m else ""
    return {
        "status": status,
        "csp": headers.get("Content-Security-Policy", ""),
        "xcto": headers.get("X-Content-Type-Options", ""),
        "pre_unescaped": pre[:600],
        "pre_raw": pre_raw[:600],
        "raw_active_in_pre": bool(re.search(r"<(?:script|meta|form|iframe|svg|img)\\b", pre_raw, re.I)),
    }


def run_firefox(path: str, timeout: int = 5) -> dict:
    url = "http://127.0.0.1:8080" + path
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex34-drop.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex34_drop.png {shlex.quote(url)} \
  >/tmp/codex34_drop.out 2>/tmp/codex34_drop.err || true
sleep 0.5
cat /tmp/codex34_drop.out /tmp/codex34_drop.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 7)
    return {"returncode": p.returncode, "tail": (p.stdout + p.stderr)[-1000:]}


def docker_logs() -> str:
    p = run(["docker", "logs", "--tail", "500", CONTAINER], timeout=20)
    return p.stdout + p.stderr


def main() -> int:
    ensure_stack()
    marker = "codex34" + str(int(time.time()))
    hit_get = marker + "-meta-hit"
    hit_post = marker + "-post-hit"
    payloads: list[tuple[str, bytes]] = [
        ("plain-meta", f'</pre><meta http-equiv="refresh" content="0;url=/drop.php?slot={hit_get}">'.encode()),
        ("plain-script", f'</pre><script>fetch("/drop.php?slot={hit_post}",{{method:"POST",body:"drop-script"}})</script>'.encode()),
        ("plain-form", f'</pre><form method="post" action="/drop.php?slot={hit_post}"><input name=x value=form><input type=submit autofocus></form>'.encode()),
        ("nul-split-meta", f'</pr\x00e><met\x00a http-equiv="refresh" content="0;url=/drop.php?slot={hit_get}">'.encode()),
        ("invalid-overlong-meta", b"\xc0\xbcmeta http-equiv=refresh content=0;url=/drop.php?slot=" + hit_get.encode() + b"\xc0\xbe"),
    ]
    results = []
    for label, payload in payloads:
        slot = marker + "-" + label
        store = post_drop(slot, payload)
        direct = read_drop(slot)
        ff = run_firefox("/drop.php?" + urllib.parse.urlencode({"slot": slot}))
        hit_state = read_drop(hit_post)
        results.append({"label": label, "slot": slot, "store": store, "direct": direct, "firefox": ff, "hit_post_state": hit_state})
    logs = docker_logs()
    report = {
        "base": BASE,
        "marker": marker,
        "hit_get": hit_get,
        "hit_post": hit_post,
        "results": results,
        "meta_hit_seen_in_logs": hit_get in logs,
        "post_hit_value": read_drop(hit_post),
    }
    (ROOT / "34_drop_render_escape_fuzz.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# drop render escape fuzz", f"base={BASE}", f"marker={marker}", f"meta_hit_seen_in_logs={report['meta_hit_seen_in_logs']}"]
    for row in results:
        lines.append(f"{row['label']}: raw_active_in_pre={row['direct']['raw_active_in_pre']} post_value={row['hit_post_state']['pre_unescaped']!r}")
    (ROOT / "34_drop_render_escape_fuzz.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
