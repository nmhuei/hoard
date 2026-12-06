#!/usr/bin/env python3
import json
import os
import re
import sys

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10366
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
        charset="UTF-8",
        tds_version="7.4",
    )


def run(cur, query, params=None):
    cur.execute(query, params or ())
    cols = [c[0] for c in cur.description] if cur.description else []
    rows = cur.fetchall() if cur.description else []
    return [dict(zip(cols, row)) for row in rows]


def print_section(name, rows):
    print(f"\n## {name}")
    for row in rows:
        print(json.dumps(row, default=str, ensure_ascii=False))


def main():
    print(f"connecting to {HOST}:{PORT} as {USER}")
    with connect() as conn:
        cur = conn.cursor(as_dict=False)
        probes = [
            ("identity", "select @@version as version, @@servername as server_name, db_name() as current_db, system_user as system_user, user_name() as db_user"),
            ("databases", "select name, database_id, create_date from sys.databases order by database_id"),
            ("server_permissions", "select * from fn_my_permissions(null, 'SERVER') order by permission_name"),
        ]
        for name, query in probes:
            try:
                print_section(name, run(cur, query))
            except Exception as exc:
                print(f"\n## {name}\nERROR {type(exc).__name__}: {exc}")

    with connect("god") as conn:
        cur = conn.cursor(as_dict=False)
        probes = [
            ("god_identity", "select db_name() as current_db, user_name() as db_user, schema_name() as default_schema"),
            ("db_permissions", "select * from fn_my_permissions(null, 'DATABASE') order by permission_name"),
            ("schemas", "select name, schema_id, principal_id from sys.schemas order by name"),
            ("objects", """
                select schema_name(o.schema_id) as schema_name, o.name, o.type, o.type_desc
                from sys.objects o
                order by schema_name(o.schema_id), o.type_desc, o.name
            """),
            ("procedures", """
                select schema_name(o.schema_id) as schema_name, o.name, m.definition
                from sys.objects o
                left join sys.sql_modules m on m.object_id = o.object_id
                where o.type in ('P','PC','FN','IF','TF')
                order by schema_name(o.schema_id), o.name
            """),
            ("tables", """
                select schema_name(t.schema_id) as schema_name, t.name
                from sys.tables t
                order by schema_name(t.schema_id), t.name
            """),
            ("columns", """
                select schema_name(t.schema_id) as schema_name, t.name as table_name,
                       c.name as column_name, ty.name as type_name, c.max_length, c.is_nullable
                from sys.tables t
                join sys.columns c on c.object_id = t.object_id
                join sys.types ty on ty.user_type_id = c.user_type_id
                order by schema_name(t.schema_id), t.name, c.column_id
            """),
        ]
        for name, query in probes:
            try:
                print_section(name, run(cur, query))
            except Exception as exc:
                print(f"\n## {name}\nERROR {type(exc).__name__}: {exc}")

        for invocation in [
            "exec [god].[dbo].[substitution]",
            "exec [dbo].[substitution]",
            "exec [god].[dbo].[substitution] ''",
            "exec [dbo].[substitution] ''",
            "exec [god].[dbo].[substitution] 'FLAG'",
            "exec [dbo].[substitution] 'FLAG'",
        ]:
            try:
                print_section(f"invoke {invocation}", run(cur, invocation))
            except Exception as exc:
                print(f"\n## invoke {invocation}\nERROR {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
