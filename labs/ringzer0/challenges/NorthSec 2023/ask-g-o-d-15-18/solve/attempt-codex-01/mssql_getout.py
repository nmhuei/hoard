#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pydeps"))

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10373
USER = "worker"
PASSWORD = "NorthSec2023!"


def run(cur, label, sql):
    print(f"\n--- {label} ---")
    print(sql)
    try:
        cur.execute(sql)
        if cur.description:
            print("COLUMNS:", [d[0] for d in cur.description])
            for row in cur.fetchall():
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
    queries = [
        (
            "execute_getout_output",
            "DECLARE @x varchar(max); EXEC god.dbo.GetOut @fragout=@x OUTPUT; SELECT @x AS fragout;",
        ),
        (
            "table_columns",
            "SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE FROM god.INFORMATION_SCHEMA.COLUMNS ORDER BY TABLE_NAME, ORDINAL_POSITION;",
        ),
        ("accounts_sample", "SELECT TOP 20 * FROM god.dbo.Accounts;"),
        ("gibberish_sample", "SELECT TOP 20 * FROM god.dbo.Gibberish;"),
        (
            "procedure_params",
            "SELECT OBJECT_NAME(p.object_id, DB_ID('god')) AS proc_name, p.name, TYPE_NAME(p.user_type_id) AS type_name, p.max_length, p.is_output "
            "FROM god.sys.parameters p JOIN god.sys.objects o ON p.object_id=o.object_id WHERE o.type='P' ORDER BY proc_name, p.parameter_id;",
        ),
    ]
    for label, sql in queries:
        run(cur, label, sql)
    conn.close()


if __name__ == "__main__":
    main()
