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


def req(path_or_url: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    url = path_or_url if path_or_url.startswith("http") else BASE + path_or_url
    request = urllib.request.Request(url, data=data, headers=headers or {})
    try:
        with OPENER.open(request, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(1_000_000)


def docker_exec(script: str, timeout: int = 30) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["docker", "exec", CONTAINER, "bash", "-lc", script],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def clear_drop(slot: str) -> None:
    p = docker_exec(f"php -r 'require \"/var/www/html/src/common.php\"; @unlink(drop_path({json.dumps(slot)}));'")
    if p.returncode != 0:
        raise RuntimeError(p.stderr)


def read_drop(slot: str) -> str:
    status, _headers, body = req("/drop.php?" + urllib.parse.urlencode({"slot": slot}))
    if status != 200:
        return f"HTTP {status}"
    text = body.decode("utf-8", "replace")
    m = re.search(r"<pre>(.*?)</pre>", text, re.S | re.I)
    return html.unescape(m.group(1)) if m else ""


def create_raw_view(markup: str, label: str) -> str:
    name = b"''''" + struct.pack("<H", 0x1800)
    body = b"&".join([
        b"name=" + urllib.parse.quote_from_bytes(name).encode(),
        b"memo=",
        b"slot=codex08-inert-" + urllib.parse.quote(label).encode(),
    ])
    status, headers, _body = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed {label}: {status} {loc}")
    return loc + "&" + urllib.parse.urlencode({"carry": markup})


def run_firefox(path: str, timeout: int = 10) -> dict:
    url = "http://127.0.0.1:8080" + path
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex08-inert.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex08_inert.png {shlex.quote(url)} \
  >/tmp/codex08_inert.out 2>/tmp/codex08_inert.err || true
sleep 1
cat /tmp/codex08_inert.out /tmp/codex08_inert.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 6)
    return {"returncode": p.returncode, "stdout_tail": p.stdout[-1000:], "stderr_tail": p.stderr[-1000:]}


def js(slot: str) -> str:
    q = urllib.parse.quote(slot)
    return (
        "fetch('http://127.0.0.1:9100/archive/receipt')"
        ".then(r=>r.text())"
        f".then(t=>fetch('/drop.php?slot={q}',{{method:'POST',body:t}}))"
        f".catch(e=>fetch('/drop.php?slot={q}',{{method:'POST',body:'ERR:'+e}}));"
    )


def cases() -> list[tuple[str, str, str]]:
    out = []
    def add(label: str, markup: str) -> None:
        out.append((label, "codex08_inert_" + label.replace("-", "_"), markup))

    add("template-shadowroot", f"<div><template shadowrootmode=\"open\"><script>{js('codex08_inert_template_shadowroot')}</script></template></div>")
    add("template-plain", f"<template><script>{js('codex08_inert_template_plain')}</script></template>")
    add("noscript", f"<noscript><script>{js('codex08_inert_noscript')}</script></noscript>")
    add("math-annotation", f"<math><semantics><mtext>x</mtext><annotation-xml encoding=\"text/html\"><script>{js('codex08_inert_math_annotation')}</script></annotation-xml></semantics></math>")
    add("svg-foreignobject", f"<svg><foreignObject><body xmlns=\"http://www.w3.org/1999/xhtml\"><script>{js('codex08_inert_svg_foreignobject')}</script></body></foreignObject></svg>")
    add("svg-script-control", f"<svg><script>{js('codex08_inert_svg_script_control')}</script></svg>")
    return out


def main() -> int:
    results = []
    for label, slot, markup in cases():
        clear_drop(slot)
        loc = create_raw_view(markup, label)
        ff = run_firefox(loc)
        value = read_drop(slot)
        results.append({"label": label, "slot": slot, "location": loc, "stored": value, "firefox": ff})
    report = {
        "base": BASE,
        "results": results,
        "hits": {row["label"]: row["stored"] for row in results if row["stored"]},
    }
    (ROOT / "24_inert_container_script_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# inert container script probe", f"base={BASE}"]
    for row in results:
        lines.append(f"{row['label']}: stored={row['stored']!r}")
    lines.append("hits=" + json.dumps(report["hits"], sort_keys=True))
    (ROOT / "24_inert_container_script_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
