#!/usr/bin/env python3
import argparse

from mssql_probe import connect, run_batch, PROC_B64


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("values", nargs="*", default=["CODA-003", "", "admin", "worker", "NorthSec2023!"])
    args = parser.parse_args()
    con = connect()
    cur = con.cursor()
    for value in args.values:
        escaped = value.replace("'", "''")
        run_batch(cur, f"exec-param-{value!r}", f"exec [dbo].[{PROC_B64}] @AAymxBn9HwG6T2 = '{escaped}'")
    con.close()


if __name__ == "__main__":
    main()
