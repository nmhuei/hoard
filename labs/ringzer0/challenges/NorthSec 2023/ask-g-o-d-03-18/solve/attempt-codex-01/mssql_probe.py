#!/usr/bin/env python3
import os
import sys

import pymssql


HOST = os.environ.get("MSSQL_HOST", "challenges.ringzer0ctf.com")
PORT = int(os.environ.get("MSSQL_PORT", "10361"))
USER = os.environ.get("MSSQL_USER", "worker")
PASSWORD = os.environ.get("MSSQL_PASSWORD", "NorthSec2023!")


QUERIES = [
    ("version", "SELECT @@version"),
    ("db_name", "SELECT DB_NAME()"),
    (
        "accessible_dbs",
        "SELECT name FROM sys.databases WHERE HAS_DBACCESS(name) = 1 ORDER BY name",
    ),
    (
        "procedures_like_error",
        """
        SELECT DB_NAME() AS dbname, s.name AS schema_name, p.name AS proc_name, p.object_id
        FROM sys.procedures p
        JOIN sys.schemas s ON s.schema_id = p.schema_id
        WHERE p.name LIKE '%Error%' OR p.name LIKE '%SQLi%' OR s.name = 'dbo'
        ORDER BY schema_name, proc_name
        """,
    ),
    (
        "god_procedures",
        """
        SELECT 'god' AS dbname, s.name AS schema_name, p.name AS proc_name, p.object_id
        FROM god.sys.procedures p
        JOIN god.sys.schemas s ON s.schema_id = p.schema_id
        ORDER BY schema_name, proc_name
        """,
    ),
    (
        "god_parameters",
        """
        SELECT OBJECT_SCHEMA_NAME(p.object_id, DB_ID('god')) AS schema_name,
               OBJECT_NAME(p.object_id, DB_ID('god')) AS proc_name,
               p.name AS param_name,
               TYPE_NAME(p.user_type_id) AS type_name,
               p.max_length,
               p.parameter_id
        FROM god.sys.parameters p
        WHERE OBJECT_NAME(p.object_id, DB_ID('god')) = 'ErrorSQLi'
        ORDER BY p.parameter_id
        """,
    ),
    (
        "god_definition",
        "SELECT OBJECT_DEFINITION(OBJECT_ID('god.dbo.ErrorSQLi'))",
    ),
]


def print_rows(cursor, label):
    print(f"\n-- {label} --")
    rows = cursor.fetchall()
    if not rows:
        print("(no rows)")
        return
    for row in rows:
        print(repr(row))


def main():
    try:
        conn = pymssql.connect(
            server=HOST,
            port=PORT,
            user=USER,
            password=PASSWORD,
            login_timeout=10,
            timeout=20,
            charset="UTF-8",
            as_dict=True,
        )
    except Exception as exc:
        print(f"CONNECT_ERROR: {exc!r}")
        return 2

    with conn:
        cursor = conn.cursor()
        for label, query in QUERIES:
            try:
                cursor.execute(query)
                print_rows(cursor, label)
            except Exception as exc:
                print(f"\n-- {label} ERROR --")
                print(repr(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
