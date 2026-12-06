#!/usr/bin/env python3
import json
import os
import re
import shutil
import sqlite3
import subprocess
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "init_public_state_audit"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-local:codex01-inited"
FLAG = "NHNC{COD10_INIT_PUBLIC_STATE_NONCE_1783290001}"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, capture_output=True, **kwargs)


def rel(p: Path):
    return str(p.relative_to(ROOT))


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    RUNTIME.mkdir(parents=True)
    for d in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / d).mkdir()

    container_env = {
        "FLAG": FLAG,
        "APP_ROOT": "/app",
        "DATA_DIR": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/data",
        "CONFIG_DIR": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/config",
        "LOG_DIR": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/logs",
        "UPLOAD_DIR": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/uploads",
        "DB_PATH": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/data/whcms.sqlite",
        "PUBLIC_KEY_PATH": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/config/uov_public.bin",
        "PRIVATE_KEY_PATH": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/run/uov_private.json",
        "SIGNER_SECRET_PATH": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/run/signer_secret",
        "WS_SOCKET_PATH": "/work/solve/attempt-codex-10/init_public_state_audit/runtime/run/whws.sock",
    }

    docker_cmd = [
        "docker",
        "run",
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{ROOT}:/work",
        "-w",
        "/work",
    ]
    for k, v in container_env.items():
        docker_cmd += ["-e", f"{k}={v}"]
    docker_cmd += [
        IMAGE,
        "bash",
        "-lc",
        "set -euo pipefail; "
        "mkdir -p \"$DATA_DIR\" \"$CONFIG_DIR\" \"$LOG_DIR\" \"$UPLOAD_DIR\" \"$(dirname \"$PRIVATE_KEY_PATH\")\"; "
        "chown -R whcms:whcms /work/solve/attempt-codex-10/init_public_state_audit/runtime; "
        "timeout -s KILL 120 gosu whcms /app/bin/whcms-init; rc=$?; "
        "chmod -R a+rX /work/solve/attempt-codex-10/init_public_state_audit/runtime || true; "
        "exit $rc",
    ]

    try:
        init = run(docker_cmd, cwd=str(ROOT), timeout=150)
        init_result = {
            "returncode": init.returncode,
            "stdout": init.stdout,
            "stderr": init.stderr,
            "timeout": False,
        }
    except subprocess.TimeoutExpired as exc:
        init_result = {
            "returncode": None,
            "stdout": exc.stdout or "",
            "stderr": exc.stderr or "",
            "timeout": True,
        }

    files = []
    for p in sorted(RUNTIME.rglob("*")):
        if p.is_file():
            data = p.read_bytes()
            text = data[:4096].decode("latin1", "replace")
            files.append(
                {
                    "path": rel(p),
                    "size": len(data),
                    "mode": oct(p.stat().st_mode & 0o7777),
                    "flag_nonce_hit": FLAG in text,
                    "interesting_terms": [w for w in ["NHNC", "flag", "secret", "whale", "reader", "admin", "password", "token"] if w.lower() in text.lower()],
                    "preview": text[:600],
                }
            )

    db_info = {}
    db_path = RUNTIME / "data" / "whcms.sqlite"
    if db_path.exists():
        con = sqlite3.connect(db_path)
        con.row_factory = sqlite3.Row
        tables = [r[0] for r in con.execute("select name from sqlite_master where type='table' order by name")]
        db_info["tables"] = tables
        for t in tables:
            rows = []
            for row in con.execute(f"select * from {t} limit 20"):
                rows.append(dict(row))
            db_info[t] = rows
        con.close()

    report = {
        "approach": "Fresh init-time public state audit: inspect generated DB/log/config files before auth to test whether no-login flag exposure is seeded at deployment.",
        "flag_nonce": FLAG,
        "init_returncode": init_result["returncode"],
        "init_stdout": init_result["stdout"],
        "init_stderr": init_result["stderr"],
        "init_timeout": init_result["timeout"],
        "docker_image": IMAGE,
        "files": files,
        "db": db_info,
    }
    report["flag_nonce_hits"] = [f for f in files if f["flag_nonce_hit"]]
    report["public_like_files"] = [
        f for f in files if any(term in f["path"] for term in ["data/", "logs/", "config/"]) and f["interesting_terms"]
    ]
    report["conclusion"] = (
        "Fresh init generated no public/log/db copy of the FLAG nonce."
        if not report["flag_nonce_hits"]
        else "Fresh init copied the FLAG nonce into generated state; inspect exposure path."
    )

    (OUT / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    summary = {
        "init_returncode": init_result["returncode"],
        "init_timeout": init_result["timeout"],
        "file_count": len(files),
        "tables": db_info.get("tables", []),
        "flag_nonce_hits": report["flag_nonce_hits"],
        "public_like_files": report["public_like_files"],
        "conclusion": report["conclusion"],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
