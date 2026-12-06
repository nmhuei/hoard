#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10374
USER = "worker"
PASSWORD = "NorthSec2023!"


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
    cur.execute(
        """
        SELECT s.name AS schema_name, p.name AS proc_name, p.object_id,
               pa.parameter_id, pa.name AS param_name, ty.name AS type_name,
               pa.max_length, pa.is_output
        FROM sys.procedures p
        JOIN sys.schemas s ON s.schema_id=p.schema_id
        LEFT JOIN sys.parameters pa ON pa.object_id=p.object_id
        LEFT JOIN sys.types ty ON ty.user_type_id=pa.user_type_id
        ORDER BY s.name, p.name, pa.parameter_id
        """
    )
    current = None
    for row in cur.fetchall():
        proc = f"{row['schema_name']}.{row['proc_name']}"
        if proc != current:
            print(f"\n=== {proc} object_id={row['object_id']} ===")
            current = proc
        if row["parameter_id"] is not None:
            print(
                f"  {row['parameter_id']}: {row['param_name']} "
                f"{row['type_name']}({row['max_length']}) output={row['is_output']}"
            )
        else:
            print("  (no params)")
    conn.close()


if __name__ == "__main__":
    main()
