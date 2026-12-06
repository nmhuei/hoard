#!/usr/bin/env python3
"""One-command live suite for a fresh cucumber-farm game host.

Order:
1. regenerate nonce-bound payloads and run the full verify-bypass/RCE battery
2. run MAC determinism / allow-list diagnostics
3. run traceback / code-shape leakage diagnostics
4. harvest flags and nonce markers from all saved outputs
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT_ROOT = HERE / "fresh-host-suite-output"


def default_nonce() -> str:
    return "CDX04_VERIFY_SUITE_" + time.strftime("%Y%m%d_%H%M%S")


def has_success_text(text: str, markers: list[str]) -> bool:
    # Nonce markers appear in printed command plans, so suite-level early stop
    # only uses the actual flag marker. Per-tool summaries still record nonces.
    return "NHNC{" in text


def run_step(cmd: list[str], out_dir: Path, label: str, markers: list[str], dry_run: bool) -> dict:
    rec = {
        "label": label,
        "cmd": cmd,
        "returncode": 0 if dry_run else None,
        "stdout_file": f"{label}.stdout.txt",
        "stderr_file": f"{label}.stderr.txt",
        "success_text_seen": False,
    }
    if dry_run:
        return rec
    proc = subprocess.run(cmd, cwd=str(ROOT), text=True, capture_output=True)
    rec["returncode"] = proc.returncode
    rec["success_text_seen"] = has_success_text(proc.stdout + proc.stderr, markers)
    (out_dir / rec["stdout_file"]).write_text(proc.stdout, encoding="utf-8", errors="replace")
    (out_dir / rec["stderr_file"]).write_text(proc.stderr, encoding="utf-8", errors="replace")
    return rec


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--nonce", default=default_nonce())
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--continue-after-error", action="store_true")
    parser.add_argument("--skip-prep", action="store_true", help="use latest payload manifests and run live_full_battery_runner directly")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    markers = [args.nonce]
    if args.skip_prep:
        battery_cmd = [
            sys.executable,
            str(HERE / "live_full_battery_runner.py"),
            "--base",
            args.base,
            "--timeout",
            str(args.timeout),
            "--marker",
            args.nonce,
        ]
        if args.continue_after_error:
            battery_cmd.append("--continue-after-error")
    else:
        battery_cmd = [
            sys.executable,
            str(HERE / "nonce_bound_live_runner.py"),
            "--base",
            args.base,
            "--nonce",
            args.nonce,
            "--timeout",
            str(args.timeout),
        ]
        if args.continue_after_error:
            battery_cmd.append("--continue-after-error")

    steps = [
        ("battery", battery_cmd),
        (
            "mac_determinism",
            [
                sys.executable,
                str(HERE / "live_mac_determinism_probe.py"),
                "--base",
                args.base,
                "--timeout",
                str(args.timeout),
            ],
        ),
        (
            "traceback_leak",
            [
                sys.executable,
                str(HERE / "live_traceback_leak_probe.py"),
                "--base",
                args.base,
                "--timeout",
                str(args.timeout),
            ],
        ),
        (
            "harvest",
            [
                sys.executable,
                str(HERE / "live_result_harvester.py"),
                "--marker",
                args.nonce,
            ],
        ),
    ]

    results = []
    for label, cmd in steps:
        rec = run_step(cmd, out_dir, label, markers, args.dry_run)
        results.append(rec)
        if rec["success_text_seen"]:
            break
        if rec["returncode"] not in (0, None) and not args.continue_after_error:
            break

    summary = {
        "base": args.base,
        "nonce": args.nonce,
        "dry_run": args.dry_run,
        "skip_prep": args.skip_prep,
        "results": results,
        "out_dir": str(out_dir.relative_to(HERE)),
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    lines = ["# live_fresh_host_suite", "", f"base: `{args.base}`", f"nonce: `{args.nonce}`", ""]
    for rec in results:
        lines.append(f"- `{rec['label']}` rc={rec['returncode']} success_text={rec['success_text_seen']} cmd=`{' '.join(rec['cmd'])}`")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if any(rec["success_text_seen"] for rec in results) else (0 if args.dry_run else 1)


if __name__ == "__main__":
    raise SystemExit(main())
