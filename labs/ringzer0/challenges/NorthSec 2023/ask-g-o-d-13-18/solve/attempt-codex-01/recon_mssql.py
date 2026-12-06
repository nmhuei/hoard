#!/usr/bin/env python3
import os
import sys
from pprint import pprint

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pydeps"))
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10371
USER = "worker"
PASSWORD = "NorthSec2023!"


def connect(database=None):
    return pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=database,
        login_timeout=10,
        timeout=20,
        as_dict=True,
    )


def run(cur, label, sql):
    print(f"\n=== {label} ===")
    print(sql)
    try:
        cur.execute(sql)
        rows = cur.fetchall()
        print(f"rows={len(rows)}")
        for row in rows[:50]:
            pprint(row)
        if len(rows) > 50:
            print(f"... truncated {len(rows) - 50} rows")
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")


def main():
    with connect() as conn:
        cur = conn.cursor()
        run(cur, "server identity", "SELECT @@version AS version, SUSER_SNAME() AS login_name, USER_NAME() AS db_user, DB_NAME() AS db_name")
        run(cur, "databases", "SELECT name FROM sys.databases ORDER BY name")

    with connect("god") as conn:
        cur = conn.cursor()
        run(cur, "god identity", "SELECT DB_NAME() AS db_name, SUSER_SNAME() AS login_name, USER_NAME() AS db_user")
        run(cur, "schemas", "SELECT name, schema_id FROM sys.schemas ORDER BY name")
        run(
            cur,
            "objects",
            "SELECT s.name AS schema_name, o.name, o.type_desc FROM sys.objects o JOIN sys.schemas s ON s.schema_id=o.schema_id ORDER BY s.name,o.name",
        )
        run(
            cur,
            "procedure metadata",
            "SELECT s.name AS schema_name, p.name, p.object_id, p.create_date, p.modify_date FROM sys.procedures p JOIN sys.schemas s ON s.schema_id=p.schema_id ORDER BY s.name,p.name",
        )
        run(
            cur,
            "procedure parameters",
            "SELECT OBJECT_SCHEMA_NAME(object_id) AS schema_name, OBJECT_NAME(object_id) AS proc_name, name, parameter_id, system_type_id, TYPE_NAME(user_type_id) AS type_name, max_length, is_output FROM sys.parameters ORDER BY schema_name,proc_name,parameter_id",
        )
        run(
            cur,
            "procedure definition",
            "SELECT OBJECT_DEFINITION(OBJECT_ID(N'[dbo].[StoredProcedure]')) AS definition",
        )
        for sql in [
            "EXEC [dbo].[StoredProcedure]",
            "EXEC [god].[dbo].[StoredProcedure]",
            "DECLARE @r int; EXEC @r = [dbo].[StoredProcedure]; SELECT @r AS return_value",
        ]:
            run(cur, "execute attempt", sql)


if __name__ == "__main__":
    main()
