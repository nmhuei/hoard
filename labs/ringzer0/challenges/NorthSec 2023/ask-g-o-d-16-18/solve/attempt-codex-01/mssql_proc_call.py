#!/usr/bin/env python3
import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10374
USER = "worker"
PASSWORD = "NorthSec2023!"

CALLS = [
    ("AskGOD", "EXEC dbo.AskGOD"),
    ("ExecuteMeIfYouCan", "EXEC dbo.ExecuteMeIfYouCan"),
    ("weird", 'EXEC dbo.[ ,~a(s"f?@]]--#);/*$\\]%^''a''+''a''["]'),
    ("corp empty", "EXEC dbo.[🏢 Corporation] ''"),
    ("corp test", "EXEC dbo.[🏢 Corporation] 'test'"),
    ("base64 empty", "EXEC dbo.[b2JmdXNjYXRlZA==] ''"),
    ("base64 test", "EXEC dbo.[b2JmdXNjYXRlZA==] 'test'"),
    ("auth worker", "EXEC dbo.Authenticate 'worker','NorthSec2023!'"),
    ("auth admin admin", "EXEC dbo.Authenticate 'admin','admin'"),
    ("boolean admin admin", "EXEC dbo.BooleanSQLi 'admin','admin'"),
    ("error admin admin", "EXEC dbo.ErrorSQLi 'admin','admin'"),
    ("union admin admin", "EXEC dbo.UnionSQLi 'admin','admin'"),
    ("substitution select", "EXEC dbo.substitution 'SELECT 1'"),
    ("slow zeros", "EXEC dbo.SlowlyButSherly '00000000000000000000000000000000000000'"),
    ("getout", "DECLARE @o varchar(max); EXEC dbo.GetOut @fragout=@o OUTPUT; SELECT @o AS out"),
    ("encrypt", "DECLARE @o varbinary(max); EXEC dbo.Encrypt N'test', @o OUTPUT; SELECT CONVERT(varchar(max), @o, 1) AS enc"),
]


def run(cur, label, sql):
    print(f"\n=== {label}: {sql} ===")
    try:
        cur.execute(sql)
        while True:
            if cur.description:
                print("columns:", [d[0] for d in cur.description])
                for row in cur.fetchall():
                    print(row)
            if not cur.nextset():
                break
    except Exception as e:
        print(f"ERROR {type(e).__name__}: {e}")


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
    for label, sql in CALLS:
        run(cur, label, sql)
    conn.close()


if __name__ == "__main__":
    main()
