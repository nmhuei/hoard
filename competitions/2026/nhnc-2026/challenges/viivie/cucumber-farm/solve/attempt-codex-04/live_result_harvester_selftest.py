#!/usr/bin/env python3
"""Self-test live_result_harvester against escaped flags and placeholders."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE / "harvester-selftest-output"
SYNTH_FLAG = "NHNC{SYNTHETIC_FLAG_DO_NOT_REPORT_123}"
PLACEHOLDER = "NHNC{...}"
MARKER = "CDX04_HARVEST_SELFTEST"


def latest_harvest_summary() -> Path:
    paths = sorted((HERE / "harvest-output").glob("*/summary.json"))
    if not paths:
        raise RuntimeError("no harvest summary found")
    return paths[-1]


def main() -> int:
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    scan_root = out_dir / "scan-root"
    scan_dir = scan_root / "full-battery-output" / "synthetic"
    scan_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "message": f"escaped flag NHNC\\u007bSYNTHETIC_FLAG_DO_NOT_REPORT_123\\u007d marker {MARKER}",
        "placeholder": PLACEHOLDER,
    }
    (scan_dir / "step01.stdout.txt").write_text(json.dumps(payload), encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(HERE / "live_result_harvester.py"),
            "--root",
            str(scan_root),
            "--marker",
            MARKER,
        ],
        cwd=str(HERE.parents[1]),
        text=True,
        capture_output=True,
    )
    summary_path = latest_harvest_summary()
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    flags = [flag for item in summary.get("findings", []) for flag in item.get("flags", [])]
    markers = [marker for item in summary.get("findings", []) for marker in item.get("markers", [])]
    ok = proc.returncode == 0 and SYNTH_FLAG in flags and PLACEHOLDER not in flags and MARKER in markers
    shutil.rmtree(scan_root, ignore_errors=True)
    result = {
        "ok": ok,
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "harvest_summary": str(summary_path.relative_to(HERE)),
        "flags": flags,
        "markers": markers,
        "scan_root_removed": not scan_root.exists(),
    }
    (out_dir / "summary.json").write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
