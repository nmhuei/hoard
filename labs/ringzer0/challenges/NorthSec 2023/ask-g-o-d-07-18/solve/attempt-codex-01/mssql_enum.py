#!/usr/bin/env python3
import os
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10365
USER = "worker"
PASSWORD = "NorthSec2023!"


def rows(cur, sql, params=None):
    cur.execute(sql, params or ())
    try:
        return cur.fetchall()
    except Exception:
        return []


def dump(label, rows_):
    print(f"--- {label} ---")
    for row in rows_:
        print(repr(row))
    print(f"ROWS={len(rows_)}")


def main():
    nonce = os.environ.get("NONCE", "enum")
    print(f"NONCE={nonce}")
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database="god",
        login_timeout=10,
        timeout=20,
        charset="UTF-8",
    )
    cur = conn.cursor()
    dump("user", rows(cur, "SELECT USER_NAME(), SUSER_SNAME(), DB_NAME()"))
    dump(
        "params",
        rows(
            cur,
            """
            SELECT OBJECT_SCHEMA_NAME(p.object_id), OBJECT_NAME(p.object_id), p.parameter_id,
                   p.name, TYPE_NAME(p.user_type_id), p.max_length, p.is_output
            FROM sys.parameters p
            WHERE OBJECT_SCHEMA_NAME(p.object_id) = 'dbo'
            ORDER BY OBJECT_NAME(p.object_id), p.parameter_id
            """,
        ),
    )
    dump(
        "objects",
        rows(
            cur,
            """
            SELECT s.name, o.name, o.type_desc, HAS_PERMS_BY_NAME(QUOTENAME(s.name)+'.'+QUOTENAME(o.name), 'OBJECT', 'EXECUTE') AS can_exec,
                   HAS_PERMS_BY_NAME(QUOTENAME(s.name)+'.'+QUOTENAME(o.name), 'OBJECT', 'VIEW DEFINITION') AS can_view
            FROM sys.objects o JOIN sys.schemas s ON o.schema_id=s.schema_id
            WHERE s.name='dbo'
            ORDER BY o.type_desc, o.name
            """,
        ),
    )
    dump(
        "definitions",
        rows(
            cur,
            """
            SELECT OBJECT_NAME(object_id), definition
            FROM sys.sql_modules
            WHERE OBJECT_SCHEMA_NAME(object_id)='dbo'
            ORDER BY OBJECT_NAME(object_id)
            """,
        ),
    )
    dump(
        "tables",
        rows(
            cur,
            """
            SELECT s.name, t.name, HAS_PERMS_BY_NAME(QUOTENAME(s.name)+'.'+QUOTENAME(t.name), 'OBJECT', 'SELECT') AS can_select
            FROM sys.tables t JOIN sys.schemas s ON t.schema_id=s.schema_id
            ORDER BY s.name, t.name
            """,
        ),
    )
    conn.close()


if __name__ == "__main__":
    main()
