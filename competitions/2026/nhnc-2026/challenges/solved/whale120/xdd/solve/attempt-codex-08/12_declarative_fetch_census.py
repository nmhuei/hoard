#!/usr/bin/env python3
from __future__ import annotations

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
BASE = f"http://127.0.0.1:{os.environ.get('APP_PORT', '18080')}"
CONTAINER = "xdd-codex08-local"
LOG_PATH = "/tmp/folio-drops/codex08_fetch_hits.log"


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


def install_hit_logger() -> None:
    php = r"""<?php
$line = ($_SERVER['REQUEST_METHOD'] ?? '?') . " " . ($_SERVER['REQUEST_URI'] ?? '?') . "\n";
file_put_contents('/tmp/folio-drops/codex08_fetch_hits.log', $line, FILE_APPEND);
header('Content-Type: image/gif');
echo base64_decode('R0lGODlhAQABAPAAAP///wAAACH5BAAAAAAALAAAAAABAAEAAAICRAEAOw==');
"""
    cmd = "cat > /var/www/html/public/codex08_hit.php <<'EOF_C12'\n" + php + "\nEOF_C12\n: > " + shlex.quote(LOG_PATH) + "\nchown www-data:www-data " + shlex.quote(LOG_PATH)
    p = docker_exec(cmd)
    if p.returncode != 0:
        raise RuntimeError(f"logger install failed stdout={p.stdout!r} stderr={p.stderr!r}")


def clear_hits() -> None:
    docker_exec(": > " + shlex.quote(LOG_PATH) + "\nchown www-data:www-data " + shlex.quote(LOG_PATH))


def read_hits() -> list[str]:
    p = docker_exec("cat " + shlex.quote(LOG_PATH) + " || true")
    return [line for line in p.stdout.splitlines() if line.strip()]


def create_raw_carry_view(markup: str, label: str) -> str:
    name = b"''''" + struct.pack("<H", 0x1800)
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name).encode(),
            b"memo=",
            b"slot=codex08-fetch-" + urllib.parse.quote(label).encode(),
        ]
    )
    status, headers, _body = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    if status != 303 or "id=" not in loc:
        raise RuntimeError(f"draft failed label={label} status={status} loc={loc!r}")
    return loc + "&" + urllib.parse.urlencode({"carry": markup})


def run_firefox_internal(internal_path: str, timeout: int = 9) -> dict:
    url = "http://127.0.0.1:8080" + internal_path
    cmd = f"""
set -euo pipefail
profile="$(mktemp -d /tmp/codex08-fetch.XXXXXX)"
timeout {timeout}s firefox-esr --headless --new-instance --no-remote --profile "$profile" \
  --screenshot /tmp/codex08_fetch.png {shlex.quote(url)} \
  >/tmp/codex08_fetch.out 2>/tmp/codex08_fetch.err || true
sleep 0.4
cat /tmp/codex08_fetch.out /tmp/codex08_fetch.err || true
rm -rf "$profile"
"""
    p = docker_exec(cmd, timeout=timeout + 5)
    return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def tag_cases() -> list[tuple[str, str]]:
    hit = "/codex08_hit.php?case="
    return [
        ("img-src", f'<img src="{hit}img">'),
        ("img-srcset", f'<img srcset="{hit}srcset1 1x, {hit}srcset2 2x">'),
        ("picture-source", f'<picture><source srcset="{hit}picture"><img src="{hit}picture-fallback"></picture>'),
        ("input-image", f'<input type="image" src="{hit}inputimage">'),
        ("svg-image", f'<svg width="10" height="10"><image href="{hit}svgimage" width="10" height="10"/></svg>'),
        ("body-background", f'<body background="{hit}bodybg">'),
        ("table-background", f'<table background="{hit}tablebg"><tr><td>x</td></tr></table>'),
        ("link-icon", f'<link rel="icon" href="{hit}icon">'),
        ("link-apple-icon", f'<link rel="apple-touch-icon" href="{hit}appleicon">'),
        ("link-manifest", f'<link rel="manifest" href="{hit}manifest">'),
        ("link-search", f'<link rel="search" type="application/opensearchdescription+xml" href="{hit}search">'),
        ("link-prefetch", f'<link rel="prefetch" href="{hit}prefetch">'),
        ("link-preload-image", f'<link rel="preload" as="image" href="{hit}preloadimage">'),
        ("link-preload-fetch", f'<link rel="preload" as="fetch" href="{hit}preloadfetch" crossorigin>'),
        ("link-modulepreload", f'<link rel="modulepreload" href="{hit}modulepreload">'),
        ("video-poster", f'<video poster="{hit}poster"></video>'),
        ("video-source", f'<video><source src="{hit}videosource" type="video/mp4"></video>'),
        ("audio-src", f'<audio src="{hit}audiosrc"></audio>'),
        ("track-src", f'<video><track src="{hit}track" kind="captions"></video>'),
        ("iframe-src", f'<iframe src="{hit}iframe"></iframe>'),
        ("object-data", f'<object data="{hit}object"></object>'),
        ("embed-src", f'<embed src="{hit}embed">'),
    ]


def main() -> int:
    install_hit_logger()
    results = []
    for label, markup in tag_cases():
        clear_hits()
        loc = create_raw_carry_view(markup, label)
        ff = run_firefox_internal(loc)
        hits = read_hits()
        results.append(
            {
                "label": label,
                "markup": markup,
                "location": loc,
                "hits": hits,
                "firefox_stdout_tail": ff["stdout"][-800:],
                "firefox_stderr_tail": ff["stderr"][-800:],
            }
        )
    report = {
        "base": BASE,
        "results": results,
        "hit_labels": [r["label"] for r in results if r["hits"]],
        "no_hit_labels": [r["label"] for r in results if not r["hits"]],
    }
    (ROOT / "12_declarative_fetch_census.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# declarative fetch census", f"base={BASE}"]
    for r in results:
        lines.append(f"{r['label']}: hits={r['hits']}")
    lines.append("hit_labels=" + json.dumps(report["hit_labels"]))
    (ROOT / "12_declarative_fetch_census.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
