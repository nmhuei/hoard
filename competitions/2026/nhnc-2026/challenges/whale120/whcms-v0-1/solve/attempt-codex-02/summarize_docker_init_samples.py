#!/usr/bin/env python3
import hashlib
import json
import sqlite3
import sys
from pathlib import Path


def file_info(path: Path):
    if not path.exists():
        return {"exists": False}
    data = path.read_bytes()
    return {
        "exists": True,
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "text_preview": data[:200].decode("utf-8", "replace"),
        "hex_preview": data[:100].hex(),
    }


def db_info(path: Path):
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


def main():
    out = Path(sys.argv[1])
    results = []
    for run in sorted(out.glob("run-*")):
        item = {
            "run": run.name,
            "signer_secret": file_info(run / "run" / "signer_secret"),
            "private_key": file_info(run / "run" / "uov_private.json"),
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
        print(item["run"], "secret", item["signer_secret"], "users", users)
    if len(results) >= 2:
        secrets = [r["signer_secret"].get("text_preview") for r in results]
        print("unique signer_secret values:", len(set(secrets)), "of", len(secrets))


if __name__ == "__main__":
    main()
