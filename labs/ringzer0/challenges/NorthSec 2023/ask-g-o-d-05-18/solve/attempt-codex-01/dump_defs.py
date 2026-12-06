#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10363
USER = "worker"
PASSWORD = "NorthSec2023!"


def main():
    conn = pymssql.connect(server=HOST, port=PORT, user=USER, password=PASSWORD, database="god", login_timeout=10, timeout=10)
    cur = conn.cursor(as_dict=True)
    cur.execute("""
        select s.name as schema_name, p.name, p.object_id
        from sys.procedures p
        join sys.schemas s on s.schema_id = p.schema_id
        order by p.object_id
    """)
    procs = cur.fetchall()
    for proc in procs:
        qname = f"[{proc['schema_name']}].[{proc['name'].replace(']', ']]')}]"
        print(f"\n## {qname} object_id={proc['object_id']}")
        try:
            cur.execute("select * from fn_my_permissions(%s, 'OBJECT') order by permission_name", (qname,))
            perms = cur.fetchall()
            print("PERMS:", ", ".join(p["permission_name"] for p in perms) or "(none)")
        except Exception as exc:
            print("PERMS_ERROR:", exc)
        try:
            cur.execute("select object_definition(%s) as definition", (proc["object_id"],))
            print(cur.fetchone()["definition"])
        except Exception as exc:
            print("DEF_ERROR:", exc)
    conn.close()


if __name__ == "__main__":
    main()
