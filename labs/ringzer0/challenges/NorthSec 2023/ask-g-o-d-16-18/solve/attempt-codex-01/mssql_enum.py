#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10374
USER = "worker"
PASSWORD = "NorthSec2023!"


def rows(cur, sql):
    cur.execute(sql)
    if not cur.description:
        return []
    return cur.fetchall()


def show(cur, label, sql, limit=50):
    print(f"\n=== {label} ===")
    try:
        out = rows(cur, sql)
        for row in out[:limit]:
            print(row)
        if len(out) > limit:
            print(f"... {len(out) - limit} more")
    except Exception as e:
        print(f"ERROR {type(e).__name__}: {e}")


def qname(schema, name):
    return f"[god].[{schema.replace(']', ']]')}].[{name.replace(']', ']]')}]"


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
    show(cur, "identity", "SELECT DB_NAME() AS db, SYSTEM_USER AS sysuser, USER_NAME() AS username")
    show(
        cur,
        "tables",
        "SELECT s.name AS schema_name, t.name AS table_name "
        "FROM sys.tables t JOIN sys.schemas s ON t.schema_id=s.schema_id "
        "ORDER BY s.name,t.name",
        200,
    )
    show(
        cur,
        "columns",
        "SELECT s.name AS schema_name, t.name AS table_name, c.name AS column_name, ty.name AS type_name, c.max_length "
        "FROM sys.tables t JOIN sys.schemas s ON t.schema_id=s.schema_id "
        "JOIN sys.columns c ON c.object_id=t.object_id "
        "JOIN sys.types ty ON ty.user_type_id=c.user_type_id "
        "ORDER BY s.name,t.name,c.column_id",
        500,
    )
    tables = rows(
        cur,
        "SELECT s.name AS schema_name, t.name AS table_name "
        "FROM sys.tables t JOIN sys.schemas s ON t.schema_id=s.schema_id "
        "ORDER BY s.name,t.name",
    )
    for t in tables:
        schema = t["schema_name"]
        table = t["table_name"]
        sql = f"SELECT TOP 20 * FROM {qname(schema, table)}"
        show(cur, f"sample {schema}.{table}", sql, 25)

    show(
        cur,
        "objects with flag-ish names",
        "SELECT type_desc, SCHEMA_NAME(schema_id) AS schema_name, name "
        "FROM sys.objects WHERE LOWER(name) LIKE '%flag%' OR LOWER(name) LIKE '%worker%' "
        "OR LOWER(name) LIKE '%secret%' OR LOWER(name) LIKE '%property%' "
        "ORDER BY type_desc,name",
        200,
    )
    conn.close()


if __name__ == "__main__":
    main()
