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
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '28080')}"
CONTAINER = "xdd-codex08-local"
LOG_PATH = "/tmp/folio-drops/codex08_datablock_hits.log"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    request = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(request, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(1_000_000)


def docker_exec(script: str, timeout: int = 30) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["docker", "exec", CONTAINER, "bash", "-lc", script], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)


def install_logger() -> None:
    php = r"""<?php
$line = ($_SERVER['REQUEST_METHOD'] ?? '?') . " " . ($_SERVER['REQUEST_URI'] ?? '?') . "\n";
file_put_contents('/tmp/folio-drops/codex08_datablock_hits.log', $line, FILE_APPEND);
header('Content-Type: text/plain; charset=utf-8');
echo 'hit';
"""
    cmd = "cat > /var/www/html/public/codex08_datablock_hit.php <<'EOF_P25'\n" + php + "\nEOF_P25\n: > " + shlex.quote(LOG_PATH) + "\nchown www-data:www-data " + shlex.quote(LOG_PATH)
    p = docker_exec(cmd)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)


def clear_hits() -> None:
    docker_exec(": > " + shlex.quote(LOG_PATH) + "\nchown www-data:www-data " + shlex.quote(LOG_PATH))


def read_hits() -> list[str]:
    p = docker_exec("cat " + shlex.quote(LOG_PATH) + " || true")
    return [line for line in p.stdout.splitlines() if line.strip()]


def create_raw_view(markup: str, label: str) -> str:
    name = b"''''" + struct.pack("<H", 0x1800)
    body = b"&".join([
        b"name=" + urllib.parse.quote_from_bytes(name).encode(),
        b"memo=",
        b"slot=codex08-datablock-" + urllib.parse.quote(label).encode(),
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
profile="$(mktemp -d /tmp/codex08-datablock.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex08_datablock.png {shlex.quote(url)} \
  >/tmp/codex08_datablock.out 2>/tmp/codex08_datablock.err || true
sleep 1
cat /tmp/codex08_datablock.out /tmp/codex08_datablock.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 6)
    return {"returncode": p.returncode, "stdout_tail": p.stdout[-1000:], "stderr_tail": p.stderr[-1000:]}


def cases() -> list[tuple[str, str]]:
    hit = "/codex08_datablock_hit.php?case="
    speculation = json.dumps({"prefetch": [{"source": "list", "urls": [hit + "spec-prefetch"]}], "prerender": [{"source": "list", "urls": [hit + "spec-prerender"]}]})
    importmap = json.dumps({"imports": {"x": hit + "importmap"}})
    return [
        ("speculationrules", f'<script type="speculationrules">{speculation}</script>'),
        ("importmap", f'<script type="importmap">{importmap}</script><script type="module">import("x")</script>'),
        ("json-data-block", f'<script type="application/json">{{"u":"{hit}json"}}</script>'),
        ("ld-json-data-block", f'<script type="application/ld+json">{{"@id":"{hit}ldjson"}}</script>'),
    ]


def main() -> int:
    install_logger()
    results = []
    for label, markup in cases():
        clear_hits()
        loc = create_raw_view(markup, label)
        ff = run_firefox(loc)
        results.append({"label": label, "location": loc, "hits": read_hits(), "firefox": ff})
    report = {
        "base": BASE,
        "results": results,
        "hit_labels": [r["label"] for r in results if r["hits"]],
    }
    (ROOT / "25_data_block_feature_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# data block feature probe", f"base={BASE}"]
    for row in results:
        lines.append(f"{row['label']}: hits={row['hits']}")
    lines.append("hit_labels=" + json.dumps(report["hit_labels"]))
    (ROOT / "25_data_block_feature_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
