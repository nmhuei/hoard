#!/usr/bin/env python3
import os
import sys
import uuid
import pymssql

HOST = os.environ.get("MSSQL_HOST", "challenges.ringzer0ctf.com")
PORT = int(os.environ.get("MSSQL_PORT", "10364"))
USER = os.environ.get("MSSQL_USER", "worker")
PASSWORD = os.environ.get("MSSQL_PASSWORD", "NorthSec2023!")


def bracket_ident(name: str) -> str:
    return "[" + name.replace("]", "]]") + "]"


def main():
    nonce = os.environ.get("VERIFY_NONCE", str(uuid.uuid4()))
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database="god",
        login_timeout=15,
        timeout=30,
        charset="UTF-8",
    )
    cur = conn.cursor(as_dict=False)
    cur.execute(
        """
        SELECT SCHEMA_NAME(schema_id), name
        FROM sys.objects
        WHERE type = 'P' AND name LIKE ' ,~a(s"f?@%'
        """
    )
    row = cur.fetchone()
    if not row:
        raise RuntimeError("target procedure not found")
    schema, proc_name = row
    proc = f"{bracket_ident(schema)}.{bracket_ident(proc_name)}"
    cur.execute(f"EXEC {proc}")
    flag_row = cur.fetchone()
    if not flag_row or not flag_row[0]:
        raise RuntimeError("procedure returned no flag")
    flag = str(flag_row[0])
    print(f"NONCE={nonce}")
    print(f"FLAG={flag}")
    if not flag.startswith("FLAG-"):
        raise RuntimeError(f"unexpected flag format: {flag!r}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
