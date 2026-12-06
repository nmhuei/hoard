#!/usr/bin/env python3
import os
import sys

HOST = "challenges.ringzer0ctf.com"
PORT = 10365
USER = "worker"
PASSWORD = "NorthSec2023!"


def main():
    nonce = os.environ.get("NONCE", "probe")
    try:
        import pymssql
    except Exception as e:
        print(f"NONCE={nonce}")
        print(f"IMPORT_ERROR pymssql: {e!r}")
        return 2

    print(f"NONCE={nonce}")
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        login_timeout=10,
        timeout=20,
        charset="UTF-8",
    )
    cur = conn.cursor()
    queries = [
        ("version", "SELECT @@version"),
        ("dbs", "SELECT name FROM sys.databases ORDER BY name"),
        (
            "procedures",
            """
            SELECT DB_NAME() AS dbname, s.name AS schema_name, o.name AS obj_name, o.type_desc
            FROM sys.objects o
            JOIN sys.schemas s ON o.schema_id = s.schema_id
            WHERE o.type IN ('P','PC','X')
            ORDER BY s.name, o.name
            """,
        ),
        (
            "god_procs",
            """
            SELECT ROUTINE_CATALOG, ROUTINE_SCHEMA, ROUTINE_NAME, ROUTINE_TYPE
            FROM god.INFORMATION_SCHEMA.ROUTINES
            ORDER BY ROUTINE_SCHEMA, ROUTINE_NAME
            """,
        ),
    ]
    for label, sql in queries:
        print(f"--- {label} ---")
        try:
            cur.execute(sql)
            rows = cur.fetchall()
            for row in rows[:200]:
                print(repr(row))
            print(f"ROWS={len(rows)}")
        except Exception as e:
            print(f"ERROR {label}: {e!r}")

    calls = [
        "EXEC [god].[dbo].[🏢 Corporation]",
        "EXEC god.dbo.[🏢 Corporation]",
        "EXEC [dbo].[🏢 Corporation]",
    ]
    for sql in calls:
        print(f"--- call {sql} ---")
        try:
            cur.execute(sql)
            while True:
                try:
                    rows = cur.fetchall()
                    for row in rows:
                        print(repr(row))
                except Exception as e:
                    print(f"FETCH_ERROR: {e!r}")
                if not cur.nextset():
                    break
        except Exception as e:
            print(f"CALL_ERROR: {e!r}")
    conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
