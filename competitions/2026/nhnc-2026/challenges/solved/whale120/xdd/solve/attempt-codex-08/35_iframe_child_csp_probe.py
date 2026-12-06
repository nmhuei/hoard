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


def form(fields: dict[str, bytes | str]) -> bytes:
    parts: list[bytes] = []
    for key, value in fields.items():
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
        raise RuntimeError(f"draft failed {slot}: {status} {loc!r} {body[:200]!r}")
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
    script = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex35-childcsp.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex35_childcsp.png {shlex.quote(url)} \
  >/tmp/codex35_childcsp.out 2>/tmp/codex35_childcsp.err || true
sleep 0.8
cat /tmp/codex35_childcsp.out /tmp/codex35_childcsp.err || true
rm -rf "$profile"
"""
    p = docker_exec(script, timeout=timeout + 7)
    return {"returncode": p.returncode, "tail": (p.stdout + p.stderr)[-1000:]}


def js(slot: str) -> str:
    return (
        "fetch('http://127.0.0.1:9100/archive/receipt')"
        ".then(r=>r.text())"
        f".then(t=>fetch('/drop.php?slot={urllib.parse.quote(slot)}',{{method:'POST',body:t}}))"
        f".catch(e=>fetch('/drop.php?slot={urllib.parse.quote(slot)}',{{method:'POST',body:'ERR:'+e}}))"
    )


def main() -> int:
    ensure_stack()
    cases = []
    for label in ["srcdoc-csp-attr", "srcdoc-meta-csp", "sandbox-srcdoc-csp-attr", "data-meta-csp"]:
        clear_drop("codex35-" + label)
    inner_policy = "default-src * 'unsafe-inline' data: blob:; script-src * 'unsafe-inline'; connect-src *"
    cases.append((
        "srcdoc-csp-attr",
        '<iframe csp="' + html.escape(inner_policy, quote=True) + '" srcdoc="'
        + html.escape("<script>" + js("codex35-srcdoc-csp-attr") + "</script>", quote=True)
        + '"></iframe>',
    ))
    cases.append((
        "srcdoc-meta-csp",
        '<iframe srcdoc="' + html.escape(
            '<meta http-equiv="Content-Security-Policy" content="' + html.escape(inner_policy, quote=True) + '">'
            + "<script>" + js("codex35-srcdoc-meta-csp") + "</script>",
            quote=True,
        ) + '"></iframe>',
    ))
    cases.append((
        "sandbox-srcdoc-csp-attr",
        '<iframe sandbox="allow-scripts allow-same-origin" csp="' + html.escape(inner_policy, quote=True) + '" srcdoc="'
        + html.escape("<script>" + js("codex35-sandbox-srcdoc-csp-attr") + "</script>", quote=True)
        + '"></iframe>',
    ))
    data_doc = '<meta http-equiv="Content-Security-Policy" content="' + html.escape(inner_policy, quote=True) + '"><script>' + js("codex35-data-meta-csp") + "</script>"
    cases.append(("data-meta-csp", '<iframe src="data:text/html,' + urllib.parse.quote(data_doc) + '"></iframe>'))

    results = []
    for label, markup in cases:
        slot = "codex35-" + label
        # Actual JS slots use hyphenated labels after codex35- above.
        for candidate in [slot, slot.replace("srcdoc-csp-attr", "srcdoc-csp-attr"), slot.replace("srcdoc-meta-csp", "srcdoc-meta-csp")]:
            clear_drop(candidate)
        loc = create_raw_note(markup, slot)
        before = read_drop(slot)
        ff = run_firefox(loc)
        after_slots = {s: read_drop(s) for s in [
            "codex35-srcdoc-csp-attr",
            "codex35-srcdoc-meta-csp",
            "codex35-sandbox-srcdoc-csp-attr",
            "codex35-data-meta-csp",
        ]}
        results.append({"label": label, "location": loc, "before": before, "after_slots": after_slots, "firefox": ff})

    hits = {row["label"]: {k: v for k, v in row["after_slots"].items() if v} for row in results}
    report = {"base": BASE, "results": results, "hits": hits}
    (ROOT / "35_iframe_child_csp_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# iframe child csp probe", f"base={BASE}", "hits=" + json.dumps(hits, sort_keys=True)]
    for row in results:
        lines.append(row["label"] + ": " + json.dumps({k: v for k, v in row["after_slots"].items() if v}, sort_keys=True))
    (ROOT / "35_iframe_child_csp_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
