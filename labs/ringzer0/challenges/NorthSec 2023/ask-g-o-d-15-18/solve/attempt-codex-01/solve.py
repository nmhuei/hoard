#!/usr/bin/env python3
import os
import secrets
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pydeps"))

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10373
USER = "worker"
PASSWORD = "NorthSec2023!"


def fetch_flag():
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        login_timeout=10,
        timeout=20,
        tds_version="7.4",
    )
    try:
        cur = conn.cursor()
        cur.execute(
            "DECLARE @flag varchar(max); "
            "EXEC god.dbo.GetOut @fragout=@flag OUTPUT; "
            "SELECT @flag AS flag;"
        )
        row = cur.fetchone()
        if not row or not row[0]:
            raise RuntimeError("GetOut returned no flag")
        return row[0]
    finally:
        conn.close()


def main():
    nonce = os.environ.get("VERIFY_NONCE") or secrets.token_hex(12)
    flag = fetch_flag()
    print(f"NONCE={nonce}")
    print(f"FLAG={flag}")


if __name__ == "__main__":
    main()
