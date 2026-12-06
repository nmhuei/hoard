#!/usr/bin/env python3
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
from pathlib import Path


ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-02"
DIST = ATTEMPT / "work" / "handout-extract" / "dist"
OUT = ATTEMPT / "work" / "init-runtime-samples"


def read_file(path):
    if not path.exists():
        return {"exists": False}
    data = path.read_bytes()
    return {"exists": True, "len": len(data), "sha256": hashlib.sha256(data).hexdigest(), "text": data[:500].decode("utf-8", "replace"), "hex": data[:200].hex()}


def db_rows(path):
    if not path.exists():
        return {"exists": False}
    con = sqlite3.connect(path)
    cur = con.cursor()
    tables = cur.execute("select name, sql from sqlite_master order by name").fetchall()
    rows = {}
    for name, _ in tables:
        if not name.startswith("sqlite_"):
            rows[name] = cur.execute(f"select * from {name}").fetchall()
    con.close()
    return {"exists": True, "tables": tables, "rows": rows}


def run_one(i):
    base = OUT / f"run-{i}"
    if base.exists():
        shutil.rmtree(base)
    for d in ["data", "config", "logs", "uploads", "run"]:
        (base / d).mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update(
        {
            "APP_ROOT": str(DIST),
            "DATA_DIR": str(base / "data"),
            "CONFIG_DIR": str(base / "config"),
            "LOG_DIR": str(base / "logs"),
            "UPLOAD_DIR": str(base / "uploads"),
            "DB_PATH": str(base / "data" / "whcms.sqlite"),
            "PUBLIC_KEY_PATH": str(base / "config" / "uov_public.bin"),
            "PRIVATE_KEY_PATH": str(base / "run" / "uov_private.json"),
            "SIGNER_SECRET_PATH": str(base / "run" / "signer_secret"),
            "SIGNER_URL": "http://127.0.0.1:19100",
            "HTTP_PORT": "18080",
            "SIGNER_PORT": "19100",
            "WS_SOCKET_PATH": str(base / "run" / "whws.sock"),
        }
    )
    proc = subprocess.run([str(DIST / "bin" / "whcms-init")], cwd=str(DIST), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    (base / "stdout.log").write_bytes(proc.stdout)
    (base / "stderr.log").write_bytes(proc.stderr)
    return {
        "run": i,
        "returncode": proc.returncode,
        "stdout_tail": proc.stdout.decode("utf-8", "replace")[-2000:],
        "stderr_tail": proc.stderr.decode("utf-8", "replace")[-4000:],
        "signer_secret": read_file(base / "run" / "signer_secret"),
        "private_key": read_file(base / "run" / "uov_private.json"),
        "public_key": read_file(base / "config" / "uov_public.bin"),
        "selftest": read_file(base / "logs" / "uov-selftest.log"),
        "db": db_rows(base / "data" / "whcms.sqlite"),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    results = []
    for i in range(3):
        r = run_one(i)
        results.append(r)
        print("run", i, "rc", r["returncode"], "secret", r["signer_secret"], "users", r["db"].get("rows", {}).get("users"))
    (OUT / "summary.json").write_text(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
