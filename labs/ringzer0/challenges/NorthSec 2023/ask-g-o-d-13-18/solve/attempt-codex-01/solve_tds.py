#!/usr/bin/env python3
import os
import secrets
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pydeps_tds"))
import pytds

HOST = "challenges.ringzer0ctf.com"
PORT = 10371
USER = "worker"
PASSWORD = "NorthSec2023!"


def main():
    nonce = os.environ.get("VERIFY_NONCE") or secrets.token_hex(8)
    with pytds.connect(
        server=HOST,
        port=PORT,
        database="god",
        user=USER,
        password=PASSWORD,
        login_timeout=10,
        timeout=20,
    ) as conn:
        cur = conn.cursor()
        cur.execute("SELECT dbo.StoredProcedure() AS flag, %s AS nonce", (nonce,))
        flag, echoed = cur.fetchone()
    print(f"NONCE={echoed}")
    print(f"FLAG={flag}")


if __name__ == "__main__":
    main()
