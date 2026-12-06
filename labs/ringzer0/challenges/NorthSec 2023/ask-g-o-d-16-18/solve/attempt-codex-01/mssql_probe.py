#!/usr/bin/env python3
import os
import sys

HOST = "challenges.ringzer0ctf.com"
PORT = 10374
USER = "worker"
PASSWORD = "NorthSec2023!"


def main():
    try:
        import pymssql
    except Exception as e:
        print(f"IMPORT_ERROR pymssql: {e}")
        return 2

    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        login_timeout=10,
        timeout=20,
        as_dict=True,
    )
    cur = conn.cursor()

    queries = [
        ("version", "SELECT @@version AS v"),
        ("current", "SELECT DB_NAME() AS db, SYSTEM_USER AS system_user, USER_NAME() AS user_name"),
        ("dbs", "SELECT name FROM sys.databases ORDER BY name"),
        ("schemas", "SELECT name FROM god.sys.schemas ORDER BY name"),
        (
            "procs",
            "SELECT s.name AS schema_name, p.name AS proc_name "
            "FROM god.sys.procedures p JOIN god.sys.schemas s ON p.schema_id=s.schema_id "
            "ORDER BY s.name,p.name",
        ),
        (
            "proc_params",
            "SELECT p.name AS proc_name, pa.name AS param_name, t.name AS type_name, "
            "pa.max_length, pa.is_output "
            "FROM god.sys.procedures p "
            "JOIN god.sys.parameters pa ON p.object_id=pa.object_id "
            "JOIN god.sys.types t ON pa.user_type_id=t.user_type_id "
            "WHERE p.name='GetWorkerProperty' "
            "ORDER BY pa.parameter_id",
        ),
        (
            "proc_def",
            "SELECT OBJECT_DEFINITION(OBJECT_ID('god.dbo.GetWorkerProperty')) AS definition",
        ),
    ]
    for label, sql in queries:
        print(f"\n=== {label} ===")
        try:
            cur.execute(sql)
            for row in cur.fetchall():
                print(row)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")

    calls = [
        "EXEC god.dbo.GetWorkerProperty",
        "EXEC [god].[dbo].[GetWorkerProperty]",
        "EXEC god.dbo.GetWorkerProperty @PropertyName='flag'",
        "EXEC god.dbo.GetWorkerProperty @Property='flag'",
        "EXEC god.dbo.GetWorkerProperty 'flag'",
        "EXEC god.dbo.GetWorkerProperty 'FLAG'",
        "EXEC god.dbo.GetWorkerProperty 'password'",
        "EXEC god.dbo.GetWorkerProperty 'name'",
    ]
    for sql in calls:
        print(f"\n=== call: {sql} ===")
        try:
            cur.execute(sql)
            while True:
                if cur.description:
                    cols = [d[0] for d in cur.description]
                    print("columns:", cols)
                    for row in cur.fetchall():
                        print(row)
                if not cur.nextset():
                    break
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")

    conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
