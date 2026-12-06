#!/usr/bin/env python3
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path


def file_info(path: Path) -> dict:
    if not path.exists():
        return {"exists": False}
    data = path.read_bytes()
    return {
        "exists": True,
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "text_preview": data[:500].decode("utf-8", "replace"),
        "hex": data.hex(),
    }


def db_info(path: Path) -> dict:
    if not path.exists():
        return {"exists": False}
    con = sqlite3.connect(path)
    cur = con.cursor()
    tables = cur.execute("select name, sql from sqlite_master order by name").fetchall()
    rows = {}
    for name, _sql in tables:
        if not name.startswith("sqlite_"):
            rows[name] = cur.execute(f"select * from {name}").fetchall()
    con.close()
    return {"exists": True, "tables": tables, "rows": rows}


def main() -> None:
    out = Path(sys.argv[1])
    results = []
    for run in sorted(out.glob("run-*")):
        priv = file_info(run / "run" / "uov_private.json")
        ids = []
        if priv.get("exists"):
            ids = sorted(set(re.findall(r"[0-9a-fA-F]{32}", (run / "run" / "uov_private.json").read_text(errors="replace"))))
        item = {
            "run": run.name,
            "exit_code": (run / "exit-code.txt").read_text(errors="replace").strip() if (run / "exit-code.txt").exists() else "",
            "signer_secret": file_info(run / "run" / "signer_secret"),
            "private_key": priv,
            "private_key_32hex_candidates": ids[:20],
            "public_key": file_info(run / "config" / "uov_public.bin"),
            "selftest_log": file_info(run / "logs" / "uov-selftest.log"),
            "db": db_info(run / "data" / "whcms.sqlite"),
            "docker_stdout": file_info(run / "docker-run.out"),
            "docker_stderr": file_info(run / "docker-run.err"),
        }
        results.append(item)
    (out / "summary.json").write_text(json.dumps(results, indent=2, sort_keys=True))
    for item in results:
        users = item["db"].get("rows", {}).get("users")
        secret = item["signer_secret"]
        print(item["run"], "secret", secret.get("text_preview"), "sha256", secret.get("sha256"), "users", users)
    secrets = [r["signer_secret"].get("text_preview") for r in results]
    print("unique signer_secret values:", len(set(secrets)), "of", len(secrets))


if __name__ == "__main__":
    main()
