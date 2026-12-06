#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
from pathlib import Path


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def file_summary(path: Path):
    if not path.exists():
        return {"exists": False}
    data = path.read_bytes()
    return {
        "exists": True,
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "repr": data[:160].decode("latin1", "replace"),
        "hex": data[:80].hex(),
    }


def db_summary(path: Path):
    if not path.exists():
        return {"exists": False}
    out = {"exists": True, "size": path.stat().st_size}
    try:
        con = sqlite3.connect(path)
        cur = con.cursor()
        out["tables"] = cur.execute("select name, sql from sqlite_master order by name").fetchall()
        rows = {}
        for name, _sql in out["tables"]:
            if name.startswith("sqlite_"):
                continue
            rows[name] = cur.execute(f"select * from {name}").fetchall()
        out["rows"] = rows
        con.close()
    except Exception as e:
        out["error"] = str(e)
    return out


def run_once(root: Path, attempt: Path, idx: int):
    dist = attempt / "visual_lsb_work" / "extract" / "dist"
    bin_path = dist / "bin" / "whcms-init"
    bin_path.chmod(bin_path.stat().st_mode | 0o111)
    base = attempt / "secret_provenance" / "init_samples" / f"run{idx}"
    if base.exists():
        shutil.rmtree(base)
    for d in ["data", "config", "logs", "uploads", "run"]:
        (base / d).mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update(
        {
            "APP_ROOT": str(dist),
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
    proc = subprocess.run(
        [str(bin_path)],
        cwd=str(dist),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=90,
    )
    (base / "stdout.log").write_bytes(proc.stdout)
    (base / "stderr.log").write_bytes(proc.stderr)
    return {
        "run": idx,
        "base": rel(base, root),
        "returncode": proc.returncode,
        "stdout": proc.stdout.decode("latin1", "replace")[-2000:],
        "stderr": proc.stderr.decode("latin1", "replace")[-4000:],
        "signer_secret": file_summary(base / "run" / "signer_secret"),
        "private_key": file_summary(base / "run" / "uov_private.json"),
        "public_key": file_summary(base / "config" / "uov_public.bin"),
        "db": db_summary(base / "data" / "whcms.sqlite"),
        "selftest_log": file_summary(base / "logs" / "uov-selftest.log"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--attempt", required=True)
    ap.add_argument("--runs", type=int, default=3)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    attempt = (root / args.attempt).resolve()
    outdir = attempt / "secret_provenance" / "init_samples"
    outdir.mkdir(parents=True, exist_ok=True)
    results = []
    for i in range(args.runs):
        try:
            r = run_once(root, attempt, i)
        except subprocess.TimeoutExpired as e:
            r = {"run": i, "timeout": True, "stdout": (e.stdout or b"").decode("latin1", "replace"), "stderr": (e.stderr or b"").decode("latin1", "replace")}
        except Exception as e:
            r = {"run": i, "error": repr(e)}
        results.append(r)
        print(f"[+] run {i}: {json.dumps({k:r.get(k) for k in ['returncode','timeout','error']}, sort_keys=True)}")
        if r.get("signer_secret"):
            print(f"    signer_secret {r['signer_secret']}")
        if r.get("stderr"):
            print(f"    stderr_tail {r['stderr'][-300:]!r}")
    (outdir / "summary.json").write_text(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
