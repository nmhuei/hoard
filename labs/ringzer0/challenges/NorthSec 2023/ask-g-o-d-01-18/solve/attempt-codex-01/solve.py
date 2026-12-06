#!/usr/bin/env python3
import argparse
import pymssql


HOST = "challenges.ringzer0ctf.com"
PORT = 10359
USER = "worker"
PASSWORD = "NorthSec2023!"
DATABASE = "god"
PROC = "b2JmdXNjYXRlZA=="
KEY = "e5ebcdce4d0d9691da5e7f374fb2e7fb"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", required=True)
    args = parser.parse_args()
    print(f"NONCE={args.nonce}")
    con = pymssql.connect(
        server=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DATABASE,
        login_timeout=10,
        timeout=20,
        charset="UTF-8",
    )
    cur = con.cursor()
    cur.execute(f"EXEC [dbo].[{PROC}] @AAymxBn9HwG6T2 = %s", (KEY,))
    flags = []
    while True:
        if cur.description:
            for row in cur.fetchall():
                for value in row:
                    if isinstance(value, str) and value.startswith("FLAG-"):
                        flags.append(value)
        if not cur.nextset():
            break
    con.close()
    if not flags:
        raise SystemExit("no flag returned")
    flag = flags[0]
    if not flag.startswith("FLAG-"):
        raise SystemExit(f"unexpected flag format: {flag!r}")
    print(f"FLAG={flag}")


if __name__ == "__main__":
    main()
