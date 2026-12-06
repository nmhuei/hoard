#!/usr/bin/env python3
"""Poll challenge notes for a fresh instance URL and optionally run the fresh-host suite."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "watch-output"
URL_RE = re.compile(r"http://[A-Za-z0-9_.-]*chal3\.teagod\.tech:8001/?")


def read_sources() -> str:
    paths = [
        ROOT / "solve" / "INBOX.md",
        HERE / "findings.md",
        HERE / "continuation.txt",
    ]
    text = ""
    for path in paths:
        if path.exists():
            text += "\n" + path.read_text(encoding="utf-8", errors="replace")
    return text


def candidate_urls() -> list[str]:
    urls = []
    for url in URL_RE.findall(read_sources()):
        base = url.rstrip("/") + "/"
        if base == "http://chal3.teagod.tech:8001/":
            continue
        if base not in urls:
            urls.append(base)
    return urls


def api_state_live(base: str) -> dict:
    url = base.rstrip("/") + "/api/state"
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "codex-cucumber-watch/1.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            body = resp.read(300_000)
            text = body.decode("utf-8", "replace")
            return {
                "base": base,
                "status": resp.status,
                "length": len(body),
                "looks_live": resp.status == 200 and "actionToken" in text and "cucumbers" in text,
                "preview": text[:300],
            }
    except urllib.error.HTTPError as exc:
        body = exc.read(1000)
        return {"base": base, "status": exc.code, "length": len(body), "looks_live": False, "preview": body.decode("utf-8", "replace")[:300]}
    except Exception as exc:
        return {"base": base, "status": None, "length": 0, "looks_live": False, "error": repr(exc)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=90)
    parser.add_argument("--interval", type=int, default=10)
    parser.add_argument("--run", action="store_true", help="run live_fresh_host_suite.py when a live URL is found")
    parser.add_argument("--continue-after-error", action="store_true")
    args = parser.parse_args()

    run_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    deadline = time.time() + args.seconds
    observations = []
    launched = None
    while time.time() <= deadline:
        urls = candidate_urls()
        probe_rows = [api_state_live(url) for url in urls]
        rec = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "urls": urls, "probes": probe_rows}
        observations.append(rec)
        live = [row["base"] for row in probe_rows if row.get("looks_live")]
        if live:
            base = live[0]
            if args.run:
                cmd = [
                    "python3",
                    str(HERE / "live_fresh_host_suite.py"),
                    "--base",
                    base,
                ]
                if args.continue_after_error:
                    cmd.append("--continue-after-error")
                proc = subprocess.run(cmd, cwd=str(ROOT), text=True, capture_output=True)
                (run_dir / "fresh_suite.stdout.txt").write_text(proc.stdout, encoding="utf-8", errors="replace")
                (run_dir / "fresh_suite.stderr.txt").write_text(proc.stderr, encoding="utf-8", errors="replace")
                launched = {"base": base, "cmd": cmd, "returncode": proc.returncode}
            else:
                launched = {"base": base, "cmd": None, "returncode": None}
            break
        time.sleep(args.interval)

    summary = {"seconds": args.seconds, "interval": args.interval, "observations": observations, "launched": launched}
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# watch_inbox_for_instance", "", f"seconds: {args.seconds}", f"launched: {launched}", ""]
    for rec in observations:
        lines.append(f"- {rec['time']} urls={rec['urls']} live={[p['base'] for p in rec['probes'] if p.get('looks_live')]}")
    (run_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if launched else 2


if __name__ == "__main__":
    raise SystemExit(main())
