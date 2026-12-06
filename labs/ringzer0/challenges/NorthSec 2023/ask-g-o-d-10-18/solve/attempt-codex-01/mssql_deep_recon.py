#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "vendor"))
import pytds

HOST = "challenges.ringzer0ctf.com"
PORT = 10368
USER = "worker"
PASSWORD = "NorthSec2023!"
DATABASE = "god"


def emit(label, cur):
    print(f"--- {label} ---")
    if cur.description:
        print("\t".join(d[0] for d in cur.description))
        rows = cur.fetchall()
        for row in rows:
            print("\t".join("" if v is None else str(v).replace("\n", "\\n") for v in row))
        print(f"[{len(rows)} row(s)]")
    else:
        print("[no result set]")


def run(cur, label, sql):
    try:
        cur.execute(sql)
        emit(label, cur)
    except Exception as exc:
        print(f"--- {label} ERROR ---")
        print(repr(exc))


def main():
    with pytds.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DATABASE,
        timeout=10,
        login_timeout=10,
        autocommit=True,
    ) as conn:
        cur = conn.cursor()
        run(
            cur,
            "columns",
            """
            select object_schema_name(c.object_id) schema_name, object_name(c.object_id) object_name,
                   c.column_id, c.name, type_name(c.user_type_id) type_name, c.max_length
            from sys.columns c
            where object_name(c.object_id) in ('Accounts','Gibberish','flags')
            order by schema_name, object_name, c.column_id
            """,
        )
        run(
            cur,
            "all_proc_defs",
            """
            select o.name, m.definition
            from sys.objects o
            join sys.sql_modules m on m.object_id = o.object_id
            where o.type in ('P','FN','IF','TF')
            order by o.name
            """,
        )
        for label, sql in [
            ("select_accounts", "select top 5 * from dbo.Accounts"),
            ("select_flags", "select top 5 * from dbo.flags"),
            ("count_accounts", "select count(*) from dbo.Accounts"),
            ("update_output_probe", "update dbo.Accounts set password = password output inserted.username, inserted.password where 1=0"),
        ]:
            run(cur, label, sql)


if __name__ == "__main__":
    main()
