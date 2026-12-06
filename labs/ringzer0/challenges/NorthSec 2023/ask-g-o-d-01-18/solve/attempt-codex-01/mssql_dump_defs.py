#!/usr/bin/env python3
from mssql_probe import connect, run_batch


def main():
    con = connect()
    cur = con.cursor()
    cur.execute("""
select s.name, o.name, o.type_desc, m.definition
from sys.sql_modules m
join sys.objects o on o.object_id = m.object_id
join sys.schemas s on s.schema_id = o.schema_id
where o.is_ms_shipped = 0
order by o.type_desc, o.name
""")
    print("=== module definitions ===")
    for schema, name, typ, definition in cur.fetchall():
        print(f"\n--- {schema}.{name} ({typ}) ---")
        print(definition)
    con.close()


if __name__ == "__main__":
    main()
