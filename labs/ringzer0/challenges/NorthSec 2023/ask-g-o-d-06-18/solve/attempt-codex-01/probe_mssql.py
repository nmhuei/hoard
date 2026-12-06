#!/usr/bin/env python3
import os
import sys
import pymssql

HOST = os.environ.get("MSSQL_HOST", "challenges.ringzer0ctf.com")
PORT = int(os.environ.get("MSSQL_PORT", "10364"))
USER = os.environ.get("MSSQL_USER", "worker")
PASSWORD = os.environ.get("MSSQL_PASSWORD", "NorthSec2023!")

PROC_RAW = ' ,~a(s"f?@]]]]--#);/*$\\]]%^\'a\'+\'a\'["'


def bracket_ident(name: str) -> str:
    return "[" + name.replace("]", "]]") + "]"


def run(cur, label, query):
    print(f"\n=== {label} ===")
    print(query)
    try:
        cur.execute(query)
        rows = cur.fetchall()
        if rows:
            for row in rows[:80]:
                print(repr(row))
            if len(rows) > 80:
                print(f"... {len(rows) - 80} more rows")
        else:
            print("(no rows)")
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")


def main():
    print(f"connecting to {HOST}:{PORT} as {USER}")
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        login_timeout=15,
        timeout=30,
        charset="UTF-8",
    )
    cur = conn.cursor(as_dict=False)
    queries = [
        ("version", "SELECT @@VERSION"),
        ("login-context", "SELECT SYSTEM_USER, CURRENT_USER, DB_NAME(), @@SERVERNAME"),
        ("databases", "SELECT name, database_id FROM sys.databases ORDER BY database_id"),
        ("schemas", "SELECT name, schema_id FROM sys.schemas ORDER BY schema_id"),
        ("objects-like", "SELECT SCHEMA_NAME(schema_id), name, type_desc FROM sys.objects WHERE type IN ('P','PC','X','FN','TF','IF') ORDER BY type_desc, name"),
        ("procedures-sys", "SELECT SPECIFIC_SCHEMA, SPECIFIC_NAME, ROUTINE_TYPE FROM INFORMATION_SCHEMA.ROUTINES ORDER BY SPECIFIC_SCHEMA, SPECIFIC_NAME"),
    ]
    for label, query in queries:
        run(cur, label, query)

    proc = bracket_ident(PROC_RAW)
    qualified = f"[god].[dbo].{proc}"
    attempts = [
        ("exec-qualified", f"EXEC {qualified}"),
        ("exec-qualified-no-parens", f"EXECUTE {qualified}"),
        ("exec-currentdb", f"USE [god]; EXEC [dbo].{proc}"),
        ("select-openquery-ish", f"SELECT * FROM OPENQUERY([god], 'EXEC dbo.{PROC_RAW}')"),
    ]
    for label, query in attempts:
        run(cur, label, query)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FATAL: {type(exc).__name__}: {exc}")
        sys.exit(1)
