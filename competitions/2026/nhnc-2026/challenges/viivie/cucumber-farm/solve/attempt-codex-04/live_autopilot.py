#!/usr/bin/env python3
"""One-command live exploit autopilot for a fresh cucumber-farm instance."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "autopilot-output"


def default_nonce() -> str:
    return "CDX04_VERIFY_" + time.strftime("%Y%m%d_%H%M%S")


def run(cmd: list[str], out_dir: Path, label: str, dry_run: bool = False) -> dict:
    rec = {"label": label, "cmd": cmd, "returncode": None, "stdout_file": f"{label}.stdout.txt", "stderr_file": f"{label}.stderr.txt"}
    if dry_run:
        rec["returncode"] = 0
        return rec
    proc = subprocess.run(cmd, cwd=str(ROOT), text=True, capture_output=True)
    rec["returncode"] = proc.returncode
    (out_dir / rec["stdout_file"]).write_text(proc.stdout, encoding="utf-8", errors="replace")
    (out_dir / rec["stderr_file"]).write_text(proc.stderr, encoding="utf-8", errors="replace")
    return rec


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="", help="fresh instance base URL; highest priority if supplied")
    parser.add_argument("--nonce", default=default_nonce())
    parser.add_argument("--seconds", type=int, default=90)
    parser.add_argument("--interval", type=int, default=10)
    parser.add_argument("--continue-after-error", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = OUT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    steps = []

    if args.base:
        cmd = [
            sys.executable,
            str(HERE / "live_fresh_host_suite.py"),
            "--base",
            args.base,
            "--nonce",
            args.nonce,
        ]
        if args.continue_after_error:
            cmd.append("--continue-after-error")
        steps.append(run(cmd, out_dir, "direct_base_fresh_suite", args.dry_run))
    elif os.environ.get("NHNC_TOKEN"):
        cmd = [
            sys.executable,
            str(HERE / "token_instance_live_runner.py"),
            "--nonce",
            args.nonce,
            "--run",
        ]
        if args.continue_after_error:
            cmd.append("--continue-after-error")
        steps.append(run(cmd, out_dir, "token_launch_nonce_bound", args.dry_run))
    else:
        prep_cmd = [
            sys.executable,
            str(HERE / "nonce_bound_live_runner.py"),
            "--nonce",
            args.nonce,
        ]
        steps.append(run(prep_cmd, out_dir, "prep_nonce_bound", args.dry_run))
        watch_cmd = [
            sys.executable,
            str(HERE / "watch_inbox_for_instance.py"),
            "--seconds",
            str(args.seconds),
            "--interval",
            str(args.interval),
            "--run",
        ]
        if args.continue_after_error:
            watch_cmd.append("--continue-after-error")
        steps.append(run(watch_cmd, out_dir, "watch_inbox", args.dry_run))

    harvest_cmd = [
        sys.executable,
        str(HERE / "live_result_harvester.py"),
        "--marker",
        args.nonce,
    ]
    steps.append(run(harvest_cmd, out_dir, "harvest", args.dry_run))

    summary = {
        "nonce": args.nonce,
        "base": args.base,
        "token_present": bool(os.environ.get("NHNC_TOKEN")),
        "steps": steps,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# live_autopilot",
        "",
        f"nonce: `{args.nonce}`",
        f"base: `{args.base}`",
        f"token_present: {bool(os.environ.get('NHNC_TOKEN'))}",
        "",
    ]
    for rec in steps:
        lines.append(f"- `{rec['label']}` rc={rec['returncode']} cmd=`{' '.join(rec['cmd'])}`")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if any(rec["returncode"] == 0 and rec["label"] in {"direct_base_fresh_suite", "token_launch_nonce_bound"} for rec in steps) else 2


if __name__ == "__main__":
    raise SystemExit(main())
