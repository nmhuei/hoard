#!/usr/bin/env python3
import os
import re
import sys

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10365
USER = "worker"
PASSWORD = "NorthSec2023!"
PAYLOAD = "🧑‍💼 I work for the corporation and I don't question it."


def main():
    nonce = os.environ.get("NONCE", "missing-nonce")
    conn = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database="god",
        login_timeout=10,
        timeout=20,
        charset="UTF-8",
    )
    cur = conn.cursor()
    cur.execute("EXEC [dbo].[🏢 Corporation] %s", (PAYLOAD,))
    rows = cur.fetchall()
    conn.close()

    print(f"NONCE={nonce}")
    for row in rows:
        print(repr(row))
        for value in row:
            if isinstance(value, str) and re.fullmatch(r"FLAG-[A-Za-z0-9_-]+", value):
                print(f"FLAG={value}")
                return 0
    print("NO_FLAG")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
