#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "vendor"))
import pytds


HOST = os.environ.get("MSSQL_HOST", "challenges.ringzer0ctf.com")
PORT = int(os.environ.get("MSSQL_PORT", "10368"))
USER = os.environ.get("MSSQL_USER", "worker")
PASSWORD = os.environ.get("MSSQL_PASSWORD", "NorthSec2023!")
DATABASE = os.environ.get("MSSQL_DB", "god")


QUERIES = [
    (
        "context",
        """
        select
          @@version as version,
          db_name() as current_db,
          suser_sname() as login_name,
          user_name() as db_user,
          is_srvrolemember('sysadmin') as is_sysadmin
        """,
    ),
    (
        "databases",
        "select name, database_id, create_date from sys.databases order by database_id",
    ),
    (
        "visible_objects",
        """
        select s.name as schema_name, o.name, o.type_desc
        from sys.objects o
        join sys.schemas s on s.schema_id=o.schema_id
        order by s.name, o.name
        """,
    ),
    (
        "authenticate_object",
        """
        select object_id, type_desc, create_date, modify_date
        from sys.objects
        where object_id = object_id(N'[dbo].[Authenticate]')
        """,
    ),
    (
        "authenticate_parameters",
        """
        select parameter_id, name, type_name(user_type_id) as type_name, max_length, is_output
        from sys.parameters
        where object_id = object_id(N'[dbo].[Authenticate]')
        order by parameter_id
        """,
    ),
    (
        "authenticate_definition",
        "select object_definition(object_id(N'[dbo].[Authenticate]')) as definition",
    ),
    (
        "permissions",
        """
        select class_desc, object_name(major_id) as object_name, permission_name, state_desc
        from sys.database_permissions
        where grantee_principal_id = database_principal_id()
        order by class_desc, object_name, permission_name
        """,
    ),
]


def print_rows(label, cur):
    print(f"--- {label} ---")
    cols = [d[0] for d in cur.description] if cur.description else []
    if cols:
        print("\t".join(cols))
    count = 0
    for row in cur.fetchall():
        count += 1
        print("\t".join("" if v is None else str(v).replace("\n", "\\n") for v in row))
    print(f"[{count} row(s)]")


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
        as_dict=False,
    ) as conn:
        cur = conn.cursor()
        for label, query in QUERIES:
            try:
                cur.execute(query)
                print_rows(label, cur)
            except Exception as exc:
                print(f"--- {label} ERROR ---")
                print(repr(exc))

        print("--- authenticate_exec_smoke ---")
        attempts = [
            "exec dbo.Authenticate",
            "exec dbo.Authenticate ''",
            "exec dbo.Authenticate 'admin'",
            "exec dbo.Authenticate 'admin', ''",
            "exec dbo.Authenticate 'worker', 'NorthSec2023!'",
        ]
        for sql in attempts:
            print(f"$ {sql}")
            try:
                cur.execute(sql)
                if cur.description:
                    print_rows("result", cur)
                else:
                    print("[no result set]")
            except Exception as exc:
                print(repr(exc))


if __name__ == "__main__":
    main()
