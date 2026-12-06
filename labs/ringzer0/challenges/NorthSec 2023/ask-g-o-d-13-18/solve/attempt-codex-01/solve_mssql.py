#!/usr/bin/env python3
import os
import secrets
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pydeps"))
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10371
USER = "worker"
PASSWORD = "NorthSec2023!"


def main():
    nonce = os.environ.get("VERIFY_NONCE") or secrets.token_hex(8)
    with pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database="god",
        login_timeout=10,
        timeout=20,
        as_dict=True,
    ) as conn:
        cur = conn.cursor()
        cur.execute("SELECT dbo.StoredProcedure() AS flag, %s AS nonce", (nonce,))
        row = cur.fetchone()
    print(f"NONCE={row['nonce']}")
    print(f"FLAG={row['flag']}")


if __name__ == "__main__":
    main()
