#!/usr/bin/env python3
import argparse
import base64
import os
import sys


HOST = "challenges.ringzer0ctf.com"
PORT = 10359
USER = "worker"
PASSWORD = "NorthSec2023!"
DATABASES = ["god", "master"]
PROC_B64 = "b2JmdXNjYXRlZA=="
PROC_NAME = base64.b64decode(PROC_B64).decode()


def connect():
    try:
        import pymssql
    except Exception as exc:
        print(f"missing pymssql: {exc}", file=sys.stderr)
        return None
    last = None
    for database in DATABASES:
        try:
            return pymssql.connect(
                server=HOST,
                port=PORT,
                user=USER,
                password=PASSWORD,
                database=database,
                login_timeout=10,
                timeout=20,
                charset="UTF-8",
            )
        except Exception as exc:
            last = exc
            print(f"connect database={database} failed: {exc}", file=sys.stderr)
    raise SystemExit(f"all connections failed: {last}")


def run_batch(cur, label, sql):
    print(f"\n=== {label} ===")
    print(sql)
    try:
        cur.execute(sql)
        set_no = 0
        while True:
            rows = cur.fetchall() if cur.description else []
            if cur.description:
                cols = [d[0] for d in cur.description]
                print("columns:", cols)
                for row in rows:
                    print(repr(row))
            if not cur.nextset():
                break
            set_no += 1
            print(f"-- next result set {set_no} --")
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", default=os.environ.get("NONCE", "probe"))
    args = parser.parse_args()
    print(f"NONCE={args.nonce}")
    print(f"decoded procedure component: {PROC_B64} -> {PROC_NAME!r}")
    con = connect()
    if con is None:
        raise SystemExit(2)
    cur = con.cursor()
    batches = [
        ("identity", "select @@version as version, DB_NAME() as db, SYSTEM_USER as system_user, USER_NAME() as user_name"),
        ("schemas", "select name, schema_id from sys.schemas order by name"),
        ("procedures-like", f"""
select s.name as schema_name, p.name as proc_name, object_id, type_desc
from sys.procedures p
join sys.schemas s on s.schema_id = p.schema_id
where p.name like '%{PROC_NAME}%' or p.name = '{PROC_B64}'
order by s.name, p.name
"""),
        ("sql-modules", f"""
select s.name as schema_name, o.name as obj_name, m.definition
from sys.sql_modules m
join sys.objects o on o.object_id = m.object_id
join sys.schemas s on s.schema_id = o.schema_id
where o.name like '%{PROC_NAME}%' or o.name = '{PROC_B64}'
"""),
        ("exec-bracketed", f"exec [god].[dbo].[{PROC_B64}]"),
        ("exec-decoded", f"exec [god].[dbo].[{PROC_NAME}]"),
        ("exec-with-nonce", f"exec [god].[dbo].[{PROC_B64}] @input = '{args.nonce}'"),
    ]
    for label, sql in batches:
        run_batch(cur, label, sql)
    con.close()


if __name__ == "__main__":
    main()
