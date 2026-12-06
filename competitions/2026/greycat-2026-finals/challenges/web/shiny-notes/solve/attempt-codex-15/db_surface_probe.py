#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path

import MySQLdb
import MySQLdb.cursors


DB_KW = dict(
    host="127.0.0.1",
    port=int(os.environ.get("MYSQL_PORT", "3306")),
    user=os.environ.get("MYSQL_USER", "notes"),
    passwd=os.environ.get("MYSQL_PASSWORD", "notespw"),
    db=os.environ.get("MYSQL_DATABASE", "notes"),
    charset="big5",
    cursorclass=MySQLdb.cursors.DictCursor,
)


def main() -> None:
    conn = MySQLdb.connect(**DB_KW)
    try:
        cur = conn.cursor()
        cur.execute("SHOW TABLES")
        table_key = next(iter(cur.fetchone().keys()))
        tables = []
        for row in cur.fetchall():
            tables.append(row[table_key])
        cur.execute("SHOW TABLES")
        tables = [row[table_key] for row in cur.fetchall()]

        schema = {}
        counts = {}
        samples = {}
        for table in tables:
            cur.execute(f"SHOW CREATE TABLE `{table}`")
            schema[table] = cur.fetchone()["Create Table"]
            cur.execute(f"SELECT COUNT(*) AS c FROM `{table}`")
            counts[table] = cur.fetchone()["c"]
            cur.execute(f"SELECT * FROM `{table}` LIMIT 5")
            rows = []
            for row in cur.fetchall():
                clean = {}
                for key, value in row.items():
                    if isinstance(value, bytes):
                        clean[key] = {"bytes_hex": value.hex(), "big5_replace": value.decode("big5", "replace")}
                    else:
                        clean[key] = value
                rows.append(clean)
            samples[table] = rows

        print(json.dumps({"tables": tables, "schema": schema, "counts": counts, "samples": samples}, indent=2, default=str))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
