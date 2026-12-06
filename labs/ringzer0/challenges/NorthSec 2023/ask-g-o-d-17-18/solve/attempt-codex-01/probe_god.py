#!/usr/bin/env python3
import os
import secrets
import sys

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10375
USER = "worker"
PASSWORD = "NorthSec2023!"
DATABASE = "god"


def rows(cur, query, params=()):
    cur.execute(query, params)
    if cur.description is None:
        return []
    names = [c[0] for c in cur.description]
    return [dict(zip(names, r)) for r in cur.fetchall()]


def show(title, data):
    print(f"\n## {title}")
    if not data:
        print("(none)")
        return
    for item in data:
        print(repr(item))


def try_exec(cur, sql, params=()):
    print(f"\n## EXEC {sql} {params!r}")
    try:
        cur.execute(sql, params)
        set_no = 0
        while True:
            if cur.description:
                names = [c[0] for c in cur.description]
                result = [dict(zip(names, r)) for r in cur.fetchall()]
                print(f"result_set_{set_no}: {result!r}")
                set_no += 1
            if not cur.nextset():
                break
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")


def main():
    nonce = os.environ.get("VERIFY_NONCE") or secrets.token_hex(8)
    print(f"NONCE={nonce}")
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DATABASE,
        login_timeout=15,
        timeout=30,
        charset="UTF-8",
    )
    cur = conn.cursor()

    show("whoami", rows(cur, "SELECT DB_NAME() db, SUSER_SNAME() suser, USER_NAME() dbuser, @@VERSION version"))
    show("databases", rows(cur, "SELECT name FROM sys.databases ORDER BY name"))
    show(
        "visible objects",
        rows(
            cur,
            """
            SELECT s.name AS schema_name, o.name, o.type_desc
            FROM sys.objects o
            JOIN sys.schemas s ON s.schema_id=o.schema_id
            WHERE o.is_ms_shipped=0
            ORDER BY s.name, o.type_desc, o.name
            """,
        ),
    )
    show(
        "procedure source",
        rows(
            cur,
            """
            SELECT sm.definition
            FROM sys.sql_modules sm
            JOIN sys.objects o ON o.object_id=sm.object_id
            JOIN sys.schemas s ON s.schema_id=o.schema_id
            WHERE s.name=%s AND o.name=%s
            """,
            ("dbo", "GetWorkerProperty"),
        ),
    )
    show(
        "procedure parameters",
        rows(
            cur,
            """
            SELECT p.name, t.name AS type_name, p.max_length, p.is_output
            FROM sys.parameters p
            JOIN sys.objects o ON o.object_id=p.object_id
            JOIN sys.schemas s ON s.schema_id=o.schema_id
            JOIN sys.types t ON t.user_type_id=p.user_type_id
            WHERE s.name=%s AND o.name=%s
            ORDER BY p.parameter_id
            """,
            ("dbo", "GetWorkerProperty"),
        ),
    )

    try_exec(cur, "EXEC [god].[dbo].[GetWorkerProperty]")
    for prop in ["flag", "FLAG", "password", "secret", "key", "token", "maintenance", "worker"]:
        try_exec(cur, "EXEC [god].[dbo].[GetWorkerProperty] %s", (prop,))

    conn.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FATAL: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise
