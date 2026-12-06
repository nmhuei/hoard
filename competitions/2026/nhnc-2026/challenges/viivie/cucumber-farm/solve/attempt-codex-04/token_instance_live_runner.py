#!/usr/bin/env python3
"""Create a fresh instance from NHNC_TOKEN, then run the fresh-host suite."""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from http.cookiejar import CookieJar
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "token-launch-output"
INSTANCER = "http://chal3.teagod.tech:8001/"
URL_RE = re.compile(r"https?://[A-Za-z0-9_.-]*chal3\.teagod\.tech:8001/?")


@dataclass
class HttpRow:
    label: str
    url: str
    final_url: str
    status: int | None
    length: int
    error: str
    preview: str


def redact(text: str, token: str) -> str:
    return text.replace(token, "[REDACTED_TOKEN]") if token else text


def read_inputs(body: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for raw in re.findall(r"<input\b([^>]+)>", body, flags=re.I | re.S):
        name = re.search(r'name=["\']?([^"\' >]+)', raw, re.I)
        value = re.search(r'value=["\']?([^"\'>]*)', raw, re.I)
        if name:
            fields[html.unescape(name.group(1))] = html.unescape(value.group(1)) if value else ""
    return fields


def collect_urls(*texts: str) -> list[str]:
    urls = []
    for text in texts:
        for url in URL_RE.findall(html.unescape(text)):
            base = url.rstrip("/") + "/"
            if base == INSTANCER:
                continue
            if base not in urls:
                urls.append(base)
    return urls


def request(opener, method: str, url: str, token: str, data: dict[str, str] | None = None) -> tuple[HttpRow, str]:
    encoded = None
    headers = {"User-Agent": "codex-cucumber-token-launch/1.0", "Accept": "*/*"}
    if data is not None:
        encoded = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=encoded, method=method, headers=headers)
    status = None
    final_url = url
    body = b""
    err = ""
    try:
        with opener.open(req, timeout=18) as resp:
            status = resp.status
            final_url = resp.geturl()
            body = resp.read(500_000)
    except urllib.error.HTTPError as exc:
        status = exc.code
        final_url = exc.geturl()
        body = exc.read(500_000)
        err = f"HTTPError:{exc.code}"
    except Exception as exc:
        err = repr(exc)
    text = redact(body.decode("utf-8", "replace"), token)
    return HttpRow("http", url, final_url, status, len(body), err, text[:500]), text


def state_live(opener, base: str, token: str) -> tuple[HttpRow, bool]:
    row, text = request(opener, "GET", urllib.parse.urljoin(base, "/api/state"), token)
    row.label = "api_state"
    return row, row.status == 200 and "actionToken" in text and "cucumbers" in text


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--token-env", default="NHNC_TOKEN")
    parser.add_argument("--nonce", default="CDX04_VERIFY_" + time.strftime("%Y%m%d_%H%M%S"))
    parser.add_argument("--run", action="store_true", help="run live_fresh_host_suite.py after a live instance is created")
    parser.add_argument("--continue-after-error", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    token = os.environ.get(args.token_env, "")
    rows: list[HttpRow] = []
    launched = None
    candidate_urls: list[str] = []

    if not token:
        summary = {
            "token_env": args.token_env,
            "token_present": False,
            "candidate_urls": [],
            "launched": None,
            "note": "No token in environment; no create request sent.",
        }
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        (out_dir / "summary.md").write_text("# token_instance_live_runner\n\ntoken_present: false\ncreate_sent: false\n", encoding="utf-8")
        print(json.dumps(summary, indent=2))
        return 2

    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
    root_row, root_text = request(opener, "GET", INSTANCER, token)
    root_row.label = "root"
    rows.append(root_row)
    form_data = read_inputs(root_text)
    form_data["token"] = token
    form_data.setdefault("captcha", "")

    if args.dry_run:
        create_row = HttpRow("create", urllib.parse.urljoin(INSTANCER, "/create"), urllib.parse.urljoin(INSTANCER, "/create"), None, 0, "dry-run", "")
        create_text = ""
    else:
        create_row, create_text = request(opener, "POST", urllib.parse.urljoin(INSTANCER, "/create"), token, form_data)
        create_row.label = "create"
    rows.append(create_row)

    candidate_urls = collect_urls(create_row.final_url, create_text)
    live = []
    for base in candidate_urls[:3]:
        row, ok = state_live(opener, base, token)
        row.label = f"api_state_{base}"
        rows.append(row)
        if ok:
            live.append(base)

    if live and args.run and not args.dry_run:
        cmd = [
            sys.executable,
            str(HERE / "live_fresh_host_suite.py"),
            "--base",
            live[0],
            "--nonce",
            args.nonce,
        ]
        if args.continue_after_error:
            cmd.append("--continue-after-error")
        proc = subprocess.run(cmd, cwd=str(ROOT), text=True, capture_output=True)
        (out_dir / "fresh_suite.stdout.txt").write_text(proc.stdout, encoding="utf-8", errors="replace")
        (out_dir / "fresh_suite.stderr.txt").write_text(proc.stderr, encoding="utf-8", errors="replace")
        launched = {"base": live[0], "cmd": cmd, "returncode": proc.returncode}

    summary = {
        "token_env": args.token_env,
        "token_present": True,
        "dry_run": args.dry_run,
        "candidate_urls": candidate_urls,
        "live_urls": live,
        "launched": launched,
        "rows": [asdict(row) for row in rows],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# token_instance_live_runner",
        "",
        "token_present: true",
        f"candidate_urls: `{candidate_urls}`",
        f"live_urls: `{live}`",
        f"launched: `{launched}`",
        "",
    ]
    for row in rows:
        lines.append(f"- `{row.label}` status={row.status} len={row.length} final=`{row.final_url}` err={row.error!r}")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if live else 2


if __name__ == "__main__":
    raise SystemExit(main())
