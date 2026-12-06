#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "bytecode_magic_route_probe"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    script_rel = Path("solve/attempt-codex-09/bytecode_magic_route_probe.js")
    cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{CHAL}:/work",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        f"cd /work && PKG_EXECPATH=PKG_INVOKE_NODEJS /app/bin/whcms-web {script_rel}",
    ]
    cp = subprocess.run(cmd, cwd=CHAL, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env(), timeout=120)
    (OUT / "stdout.txt").write_text(cp.stdout)
    (OUT / "stderr.txt").write_text(cp.stderr)
    summary_path = OUT / "summary.json"
    summary = {}
    if summary_path.exists():
        summary = json.loads(summary_path.read_text())
    result = {
        "returncode": cp.returncode,
        "stdout_bytes": len(cp.stdout),
        "stderr_bytes": len(cp.stderr),
        "summary_exists": summary_path.exists(),
        "summary": summary,
    }
    (OUT / "runner_result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if summary_path.exists() else 1


if __name__ == "__main__":
    raise SystemExit(main())
