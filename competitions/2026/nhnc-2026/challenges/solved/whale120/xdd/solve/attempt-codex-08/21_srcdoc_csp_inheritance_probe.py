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


def ensure_container() -> None:
    status = subprocess.run(
        ["docker", "inspect", "-f", "{{.State.Running}}", CONTAINER],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if status.returncode != 0 or status.stdout.strip() != "true":
        raise RuntimeError(f"{CONTAINER} is not running; start it with 02_build_run_local_stack.sh")
    root_status, _headers, body = req("/")
    if root_status != 200 or b"Folio Desk" not in body:
        raise RuntimeError(f"local app not reachable at {BASE}, status={root_status}")


def clear_drop(slot: str) -> None:
    php = f"php -r 'require \"/var/www/html/src/common.php\"; @unlink(drop_path({json.dumps(slot)}));'"
    p = docker_exec(php)
    if p.returncode != 0:
        raise RuntimeError(f"clear_drop failed slot={slot} stdout={p.stdout!r} stderr={p.stderr!r}")


def read_drop(slot: str) -> tuple[int, str, str]:
    status, headers, body = req("/drop.php?" + urllib.parse.urlencode({"slot": slot}))
    text = body.decode("utf-8", "replace")
    value = ""
    m = re.search(r"<pre>(.*?)</pre>", text, re.S | re.I)
    if m:
        value = html.unescape(m.group(1))
    return status, headers.get("Content-Security-Policy", ""), value


def create_raw_carry_view(markup: str, label: str) -> str:
    name = b"''''" + struct.pack("<H", 0x1800)
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name).encode(),
            b"memo=",
            b"slot=codex08-srcdoc-" + urllib.parse.quote(label).encode(),
        ]
    )
    status, headers, _body = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed label={label} status={status} loc={loc!r}")
    return loc + "&" + urllib.parse.urlencode({"carry": markup})


def run_firefox_internal(internal_path: str, timeout: int = 10) -> dict:
    url = "http://127.0.0.1:8080" + internal_path
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex08-srcdoc.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex08_srcdoc.png {shlex.quote(url)} \
  >/tmp/codex08_srcdoc.out 2>/tmp/codex08_srcdoc.err || true
sleep 1.0
cat /tmp/codex08_srcdoc.out /tmp/codex08_srcdoc.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 6)
    return {"returncode": p.returncode, "stdout_tail": p.stdout[-1200:], "stderr_tail": p.stderr[-1200:]}


def js_for(slot: str) -> str:
    return (
        "fetch('http://127.0.0.1:9100/archive/receipt')"
        ".then(r=>r.text())"
        f".then(t=>fetch('/drop.php?slot={urllib.parse.quote(slot)}',{{method:'POST',body:t}}))"
        f".catch(e=>fetch('/drop.php?slot={urllib.parse.quote(slot)}',{{method:'POST',body:'ERR:'+e}}));"
    )


def cases() -> list[tuple[str, str]]:
    out = []
    direct_slot = "codex08_srcdoc_direct_script"
    out.append(("direct-script-control", f"<script>{js_for(direct_slot)}</script>"))

    srcdoc_slot = "codex08_srcdoc_iframe"
    srcdoc = f"<!doctype html><meta charset=utf-8><script>{js_for(srcdoc_slot)}</script>"
    out.append(("iframe-srcdoc", f'<iframe srcdoc="{html.escape(srcdoc, quote=True)}"></iframe>'))

    srcdoc_sandbox_slot = "codex08_srcdoc_sandbox"
    srcdoc_sandbox = f"<!doctype html><script>{js_for(srcdoc_sandbox_slot)}</script>"
    out.append(("iframe-srcdoc-sandbox-scripts", f'<iframe sandbox="allow-scripts allow-same-origin" srcdoc="{html.escape(srcdoc_sandbox, quote=True)}"></iframe>'))

    data_slot = "codex08_srcdoc_data"
    data_doc = urllib.parse.quote(f"<!doctype html><script>{js_for(data_slot)}</script>")
    out.append(("iframe-data", f'<iframe src="data:text/html,{data_doc}"></iframe>'))

    return out


def main() -> int:
    ensure_container()
    results = []
    for label, markup in cases():
        slots = re.findall(r"codex08_srcdoc_[a-z_]+", markup)
        for slot in slots:
            clear_drop(slot)
        loc = create_raw_carry_view(markup, label)
        ff = run_firefox_internal(loc)
        slot_results = {}
        for slot in sorted(set(slots)):
            status, csp, value = read_drop(slot)
            slot_results[slot] = {"status": status, "csp": csp, "value": value}
        results.append(
            {
                "label": label,
                "markup": markup,
                "location": loc,
                "slots": slot_results,
                "firefox": ff,
            }
        )
    report = {
        "base": BASE,
        "results": results,
        "hit_slots": {
            slot: data["value"]
            for result in results
            for slot, data in result["slots"].items()
            if data["value"]
        },
    }
    (ROOT / "21_srcdoc_csp_inheritance_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# srcdoc csp inheritance probe", f"base={BASE}"]
    for result in results:
        lines.append(result["label"] + ": " + json.dumps({k: v["value"] for k, v in result["slots"].items()}, sort_keys=True))
    lines.append("hit_slots=" + json.dumps(report["hit_slots"], sort_keys=True))
    (ROOT / "21_srcdoc_csp_inheritance_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
