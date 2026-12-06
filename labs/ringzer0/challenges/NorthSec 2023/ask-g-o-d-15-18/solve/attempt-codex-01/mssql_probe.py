#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pydeps"))

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10373
USER = "worker"
PASSWORD = "NorthSec2023!"


def rows(cur):
    cols = [d[0] for d in cur.description] if cur.description else []
    return cols, cur.fetchall()


def run(cur, label, sql):
    print(f"\n--- {label} ---")
    print(sql)
    try:
        cur.execute(sql)
        if cur.description:
            cols, data = rows(cur)
            print("COLUMNS:", cols)
            for row in data:
                print("ROW:", row)
        else:
            print("NO RESULTSET")
    except Exception as exc:
        print("ERROR:", repr(exc))


def main():
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        login_timeout=10,
        timeout=20,
        tds_version="7.4",
    )
    cur = conn.cursor()
    probes = [
        ("version", "SELECT @@VERSION, SYSTEM_USER, USER_NAME(), DB_NAME()"),
        ("databases", "SELECT name FROM sys.databases ORDER BY name"),
        ("current_objects", "SELECT s.name, o.name, o.type_desc FROM sys.objects o JOIN sys.schemas s ON s.schema_id=o.schema_id ORDER BY s.name,o.name"),
        ("god_objects", "SELECT s.name, o.name, o.type_desc FROM god.sys.objects o JOIN god.sys.schemas s ON s.schema_id=o.schema_id ORDER BY s.name,o.name"),
        ("procedure_definition", "SELECT OBJECT_DEFINITION(OBJECT_ID(N'god.dbo.GetOut'))"),
        ("proc_params", "SELECT p.name, t.name, p.max_length, p.is_output FROM god.sys.parameters p JOIN god.sys.types t ON p.user_type_id=t.user_type_id WHERE p.object_id=OBJECT_ID(N'god.dbo.GetOut') ORDER BY p.parameter_id"),
        ("exec_plain", "EXEC god.dbo.GetOut"),
    ]
    for label, sql in probes:
        run(cur, label, sql)
    conn.close()


if __name__ == "__main__":
    main()
