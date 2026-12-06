#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import time
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "pkg_debug_mode_probe"
SRC_DIST = ATTEMPT / "handout_peek.tCNkO9" / "dist"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
DOCKER_HOST = os.environ.get("DOCKER_HOST") or f"unix://{Path.home()}/.colima/default/docker.sock"


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def run_one(bin_name: str, extra_env: dict[str, str] | None = None, timeout: int = 10) -> dict:
    env = os.environ.copy()
    env["DOCKER_HOST"] = DOCKER_HOST
    outdir = OUT / bin_name
    outdir.mkdir(parents=True, exist_ok=True)
    runtime = outdir / "runtime"
    for sub in ["data", "config", "run", "logs", "uploads", "cache"]:
        (runtime / sub).mkdir(parents=True, exist_ok=True)
    # Use harmless placeholder config so startup can reach app code if DEBUG_PKG is ignored.
    (runtime / "run" / "signer_secret").write_text("dummysecret\n")
    (runtime / "run" / "uov_private.json").write_text('{"private":"dummy"}\n')
    (runtime / "config" / "uov_public.bin").write_bytes(b"WHUOV10")
    env_lines = "".join(f"export {k}={v!r}\n" for k, v in (extra_env or {}).items())
    script = f"""
set -euo pipefail
export APP_ROOT=/app
export DATA_DIR=/app/data
export CONFIG_DIR=/app/config
export LOG_DIR=/app/logs
export UPLOAD_DIR=/app/uploads
export DB_PATH=/app/data/whcms.sqlite
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export PRIVATE_KEY_PATH=/run/whcms/uov_private.json
export SIGNER_SECRET_PATH=/run/whcms/signer_secret
export SIGNER_URL=http://127.0.0.1:9100
export HTTP_PORT=3000
export SIGNER_PORT=9100
export WS_SOCKET_PATH=/run/whcms/whws.sock
export DEBUG_PKG=2
export SIZE_LIMIT_PKG=1
export FOLDER_LIMIT_PKG=1
export PKG_NATIVE_CACHE_PATH=/app/data/pkgcache
{env_lines}
mkdir -p /app/data/pkgcache
gosu whcms /app/bin/{bin_name}
"""
    cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{SRC_DIST / 'bin'}:/app/bin:ro",
        "-v",
        f"{SRC_DIST / 'public'}:/app/public:ro",
        "-v",
        f"{runtime / 'data'}:/app/data",
        "-v",
        f"{runtime / 'config'}:/app/config",
        "-v",
        f"{runtime / 'logs'}:/app/logs",
        "-v",
        f"{runtime / 'uploads'}:/app/uploads",
        "-v",
        f"{runtime / 'run'}:/run/whcms",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        script,
    ]
    stdout_path = outdir / "stdout.txt"
    stderr_path = outdir / "stderr.txt"
    with stdout_path.open("wb") as so, stderr_path.open("wb") as se:
        proc = subprocess.Popen(cmd, cwd=str(CHAL), env=env, stdout=so, stderr=se)
        try:
            proc.wait(timeout=timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            timed_out = True
    text = stdout_path.read_text(errors="replace") + "\nSTDERR\n" + stderr_path.read_text(errors="replace")
    terms = ["virtual file system", "/snapshot/chal/src", "server.js", "signer.js", "init.js", "auth.js", "readflag", "flag.txt", "/flag", "DEBUG_PKG", "requires the binary"]
    return {
        "bin": bin_name,
        "returncode": proc.returncode,
        "timed_out": timed_out,
        "stdout_bytes": stdout_path.stat().st_size,
        "stderr_bytes": stderr_path.stat().st_size,
        "term_counts": {t: text.lower().count(t.lower()) for t in terms},
        "head": text[:2000],
        "tail": text[-3000:],
    }


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    if not SRC_DIST.exists():
        raise SystemExit(f"missing dist copy: {SRC_DIST}")
    results = [
        run_one("whcms-web", timeout=8),
        run_one("whcms-signer", timeout=8),
        run_one("whcms-init", timeout=8),
    ]
    combined = "\n".join((OUT / r["bin"] / "stdout.txt").read_text(errors="replace") + "\n" + (OUT / r["bin"] / "stderr.txt").read_text(errors="replace") for r in results)
    summary = {
        "results": results,
        "debug_vfs_seen": "virtual file system" in combined,
        "app_path_hits": sorted(set(x for x in ["/snapshot/chal/src/server.js", "/snapshot/chal/src/signer.js", "/snapshot/chal/src/init.js", "/snapshot/chal/src/auth.js"] if x in combined)),
        "flag_terms": {t: combined.lower().count(t) for t in ["readflag", "flag.txt", "/flag", "nhnc{"]},
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
