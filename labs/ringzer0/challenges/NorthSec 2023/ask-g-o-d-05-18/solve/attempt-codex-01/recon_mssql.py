#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10363
USER = "worker"
PASSWORD = "NorthSec2023!"

QUERIES = [
    ("identity", "select @@version as version, db_name() as current_db, system_user as login_name, current_user as current_db_user, user_name() as user_name"),
    ("databases", "select name, database_id, state_desc, is_read_only from sys.databases order by database_id"),
    ("server_permissions", "select * from fn_my_permissions(null, 'SERVER') order by permission_name"),
    ("database_permissions", "select * from fn_my_permissions(null, 'DATABASE') order by permission_name"),
    ("schemas", "select name, schema_id, principal_id from sys.schemas order by name"),
    ("objects_like_temp", "select s.name as schema_name, o.name, o.type_desc, o.object_id from sys.objects o join sys.schemas s on s.schema_id=o.schema_id where o.name like '%temp%' or o.name like '%flag%' or o.name like '%god%' order by s.name,o.name"),
    ("procedures", "select s.name as schema_name, p.name, p.object_id, p.create_date, p.modify_date from sys.procedures p join sys.schemas s on s.schema_id=p.schema_id order by s.name,p.name"),
    ("proc_params", "select object_schema_name(object_id) as schema_name, object_name(object_id) as object_name, name, parameter_id, type_name(user_type_id) as type_name, max_length, is_output from sys.parameters order by object_id, parameter_id"),
    ("proc_definition", "select object_definition(object_id('dbo.createTempTable')) as dbo_def"),
    ("tables", "select s.name as schema_name, t.name, t.object_id, t.create_date, t.modify_date from sys.tables t join sys.schemas s on s.schema_id=t.schema_id order by s.name,t.name"),
]


def run_query(cur, label, sql):
    print(f"\n## {label}")
    try:
        cur.execute(sql)
        rows = cur.fetchall()
        if not rows:
            print("(no rows)")
            return
        cols = [d[0] for d in cur.description]
        print(" | ".join(cols))
        for row in rows[:200]:
            print(" | ".join(repr(x) for x in row))
        if len(rows) > 200:
            print(f"... truncated {len(rows)-200} rows")
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}")


def main():
    conn = pymssql.connect(server=HOST, port=PORT, user=USER, password=PASSWORD, database="god", login_timeout=10, timeout=10)
    cur = conn.cursor(as_dict=False)
    for label, sql in QUERIES:
        run_query(cur, label, sql)
    conn.close()


if __name__ == "__main__":
    main()
