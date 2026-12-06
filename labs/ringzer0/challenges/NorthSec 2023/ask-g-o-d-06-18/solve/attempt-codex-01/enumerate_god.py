#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10364
USER = "worker"
PASSWORD = "NorthSec2023!"


def run(cur, label, query):
    print(f"\n=== {label} ===")
    print(query)
    try:
        cur.execute(query)
        rows = cur.fetchall()
        print(f"rows={len(rows)}")
        for row in rows[:200]:
            print(repr(row))
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")


conn = pymssql.connect(server=HOST, port=PORT, user=USER, password=PASSWORD, database="god", login_timeout=15, timeout=30, charset="UTF-8")
cur = conn.cursor(as_dict=False)

queries = [
    ("context", "SELECT SYSTEM_USER, CURRENT_USER, USER_NAME(), DB_NAME(), HAS_DBACCESS('god')"),
    ("permissions", "SELECT class_desc, permission_name, state_desc, OBJECT_SCHEMA_NAME(major_id), OBJECT_NAME(major_id) FROM sys.database_permissions ORDER BY class_desc, permission_name"),
    ("principals", "SELECT name, type_desc, default_schema_name FROM sys.database_principals ORDER BY principal_id"),
    ("schemas", "SELECT name, schema_id, principal_id FROM sys.schemas ORDER BY schema_id"),
    ("objects", "SELECT object_id, SCHEMA_NAME(schema_id), name, type, type_desc, create_date, modify_date FROM sys.objects ORDER BY type_desc, name"),
    ("routines", "SELECT SPECIFIC_SCHEMA, SPECIFIC_NAME, ROUTINE_TYPE, DATA_TYPE FROM INFORMATION_SCHEMA.ROUTINES ORDER BY SPECIFIC_SCHEMA, SPECIFIC_NAME"),
    ("modules", "SELECT OBJECT_SCHEMA_NAME(object_id), OBJECT_NAME(object_id), definition FROM sys.sql_modules ORDER BY OBJECT_NAME(object_id)"),
    ("tables", "SELECT TABLE_SCHEMA, TABLE_NAME, TABLE_TYPE FROM INFORMATION_SCHEMA.TABLES ORDER BY TABLE_SCHEMA, TABLE_NAME"),
    ("columns", "SELECT TABLE_SCHEMA, TABLE_NAME, COLUMN_NAME, DATA_TYPE FROM INFORMATION_SCHEMA.COLUMNS ORDER BY TABLE_SCHEMA, TABLE_NAME, ORDINAL_POSITION"),
]
for label, query in queries:
    run(cur, label, query)
