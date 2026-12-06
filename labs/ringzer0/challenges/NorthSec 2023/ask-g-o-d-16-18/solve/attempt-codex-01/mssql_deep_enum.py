#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10374
USER = "worker"
PASSWORD = "NorthSec2023!"

QUERIES = [
    ("permissions", "SELECT * FROM fn_my_permissions(NULL, 'DATABASE') ORDER BY permission_name"),
    (
        "proc perms",
        "SELECT pr.name, pe.permission_name, pe.state_desc "
        "FROM sys.database_permissions pe "
        "JOIN sys.objects o ON pe.major_id=o.object_id "
        "JOIN sys.database_principals pr ON pe.grantee_principal_id=pr.principal_id "
        "WHERE o.name='GetWorkerProperty'",
    ),
    (
        "sql_modules",
        "SELECT OBJECT_NAME(object_id) AS name, execute_as_principal_id, uses_ansi_nulls, uses_quoted_identifier, "
        "is_schema_bound, definition FROM sys.sql_modules WHERE object_id=OBJECT_ID('dbo.GetWorkerProperty')",
    ),
    (
        "dependencies",
        "SELECT referencing_id, OBJECT_NAME(referencing_id) AS referencing, referenced_schema_name, referenced_entity_name "
        "FROM sys.sql_expression_dependencies "
        "WHERE referencing_id=OBJECT_ID('dbo.GetWorkerProperty') OR referenced_entity_name LIKE '%Worker%'",
    ),
    (
        "extended props",
        "SELECT class_desc, major_id, minor_id, name, value FROM sys.extended_properties",
    ),
    (
        "synonyms",
        "SELECT name, base_object_name FROM sys.synonyms",
    ),
    (
        "views",
        "SELECT s.name AS schema_name, v.name AS view_name FROM sys.views v JOIN sys.schemas s ON s.schema_id=v.schema_id",
    ),
    (
        "all columns worker-ish",
        "SELECT OBJECT_SCHEMA_NAME(object_id) AS schema_name, OBJECT_NAME(object_id) AS obj, name, TYPE_NAME(user_type_id) AS type_name "
        "FROM sys.columns WHERE LOWER(name) LIKE '%worker%' OR LOWER(name) LIKE '%property%' OR LOWER(name) LIKE '%flag%'",
    ),
]


def show(cur, label, sql):
    print(f"\n=== {label} ===")
    try:
        cur.execute(sql)
        if cur.description:
            print("columns:", [d[0] for d in cur.description])
            for row in cur.fetchall():
                print(row)
    except Exception as e:
        print(f"ERROR {type(e).__name__}: {e}")


def main():
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database="god",
        login_timeout=10,
        timeout=20,
        as_dict=True,
    )
    cur = conn.cursor()
    for label, sql in QUERIES:
        show(cur, label, sql)
    conn.close()


if __name__ == "__main__":
    main()
