#!/usr/bin/env python3
import os
import re
import sys
import time

HOST = os.environ.get("MSSQL_HOST", "challenges.ringzer0ctf.com")
PORT = int(os.environ.get("MSSQL_PORT", "10372"))
USER = os.environ.get("MSSQL_USER", "worker")
PASSWORD = os.environ.get("MSSQL_PASSWORD", "NorthSec2023!")
DATABASE = os.environ.get("MSSQL_DB", "god")
PROC = "SlowlyButSherly"


def rows(cur):
    cols = [d[0] for d in (cur.description or [])]
    return [dict(zip(cols, row)) for row in cur.fetchall()]


def show(title, data):
    print(f"\n=== {title} ===")
    if not data:
        print("(no rows)")
        return
    for row in data:
        print(row)


def run(cur, title, query, params=None):
    print(f"\n--- {title} ---")
    print(query)
    try:
        cur.execute(query, params or ())
        if cur.description:
            data = rows(cur)
            show(title, data)
            return data
        print("(no result set)")
        return []
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")
        return None


def main():
    try:
        import pymssql
    except ImportError:
        print("pymssql is required; install it in the sandbox container", file=sys.stderr)
        return 2

    print(f"CONNECT {HOST}:{PORT} db={DATABASE} user={USER}")
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DATABASE,
        login_timeout=8,
        timeout=30,
        as_dict=False,
    )
    conn.autocommit(True)
    cur = conn.cursor()

    run(cur, "identity", "SELECT DB_NAME() AS db, SYSTEM_USER AS system_user, USER_NAME() AS db_user, @@VERSION AS version")
    run(
        cur,
        "visible objects",
        """
        SELECT s.name AS schema_name, o.name, o.type_desc, OBJECT_DEFINITION(o.object_id) AS definition
        FROM sys.objects o
        JOIN sys.schemas s ON s.schema_id = o.schema_id
        WHERE o.name LIKE '%Slow%' OR o.name LIKE '%Sher%' OR o.name LIKE '%flag%' OR o.name LIKE '%worker%'
        ORDER BY s.name, o.name
        """,
    )
    run(
        cur,
        "proc parameters",
        """
        SELECT p.name, TYPE_NAME(p.user_type_id) AS type_name, p.max_length, p.is_output, p.parameter_id
        FROM sys.parameters p
        WHERE p.object_id = OBJECT_ID('dbo.SlowlyButSherly')
        ORDER BY p.parameter_id
        """,
    )
    run(cur, "direct definition", "SELECT OBJECT_DEFINITION(OBJECT_ID('dbo.SlowlyButSherly')) AS definition")
    run(
        cur,
        "permissions",
        """
        SELECT permission_name, state_desc
        FROM fn_my_permissions('dbo.SlowlyButSherly','OBJECT')
        ORDER BY permission_name
        """,
    )
    run(cur, "table names", "SELECT s.name AS schema_name, t.name FROM sys.tables t JOIN sys.schemas s ON s.schema_id=t.schema_id ORDER BY s.name,t.name")

    probes = [
        "EXEC dbo.SlowlyButSherly",
        "EXEC dbo.SlowlyButSherly 1",
        "EXEC dbo.SlowlyButSherly '1'",
        "DECLARE @x varchar(max); EXEC dbo.SlowlyButSherly @x OUTPUT; SELECT @x AS out_value",
    ]
    for q in probes:
        start = time.time()
        out = run(cur, f"probe {q}", q)
        print(f"elapsed={time.time() - start:.3f}s")
        text = repr(out)
        flags = sorted(set(re.findall(r"FLAG-[A-Za-z0-9_-]+", text)))
        if flags:
            print("FLAGS:", flags)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
