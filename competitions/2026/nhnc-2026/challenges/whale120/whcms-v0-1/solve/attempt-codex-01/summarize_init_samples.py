#!/usr/bin/env python3
import hashlib
import json
import sqlite3
import sys
from pathlib import Path


def rel(p: Path, root: Path) -> str:
    try:
        return str(p.relative_to(root))
    except ValueError:
        return str(p)


def file_info(p: Path):
    if not p.exists():
        return {"exists": False}
    b = p.read_bytes()
    return {
        "exists": True,
        "size": len(b),
        "repr": b.decode("latin1", "replace"),
        "hex": b.hex(),
        "sha256": hashlib.sha256(b).hexdigest(),
    }


def db_info(p: Path):
    if not p.exists():
        return {"exists": False}
    out = {"exists": True, "size": p.stat().st_size}
    con = sqlite3.connect(p)
    cur = con.cursor()
    out["schema"] = cur.execute("select name, sql from sqlite_master order by name").fetchall()
    out["users"] = cur.execute("select username, role, password_hash from users order by id").fetchall()
    out["posts"] = cur.execute("select title, body, public, author from posts order by id").fetchall()
    con.close()
    return out


def main():
    root = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    rows = []
    for run in sorted(out.glob("run*")):
        row = {
            "run": run.name,
            "path": rel(run, root),
            "stdout": (run / "stdout.log").read_text("latin1", "replace")[-1000:] if (run / "stdout.log").exists() else "",
            "stderr": (run / "stderr.log").read_text("latin1", "replace")[-2000:] if (run / "stderr.log").exists() else "",
            "signer_secret": file_info(run / "run" / "signer_secret"),
            "private_key": file_info(run / "run" / "uov_private.json"),
            "public_key": file_info(run / "config" / "uov_public.bin"),
            "selftest": file_info(run / "logs" / "uov-selftest.log"),
            "db": db_info(run / "data" / "whcms.sqlite"),
        }
        rows.append(row)
    (out / "summary.json").write_text(json.dumps(rows, indent=2, sort_keys=True))
    for row in rows:
        print(f"## {row['run']} {row['path']}")
        print(f"signer_secret: {row['signer_secret']}")
        if row["db"].get("users"):
            print(f"users: {row['db']['users']}")
        if row["stderr"]:
            print(f"stderr_tail: {row['stderr'][-400:]!r}")


if __name__ == "__main__":
    main()
