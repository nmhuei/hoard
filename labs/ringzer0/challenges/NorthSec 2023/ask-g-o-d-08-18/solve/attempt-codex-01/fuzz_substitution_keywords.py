#!/usr/bin/env python3
import json
import re

import pymssql

HOST = "challenges.ringzer0ctf.com"
PORT = 10366
USER = "worker"
PASSWORD = "NorthSec2023!"

KEYWORDS = """
ADD EXTERNAL PROCEDURE ALL FETCH PUBLIC ALTER FILE RAISERROR AND FILLFACTOR READ
ANY FOR READTEXT AS FOREIGN RECONFIGURE ASC FREETEXT REFERENCES AUTHORIZATION
FREETEXTTABLE REPLICATION BACKUP FROM RESTORE BEGIN FULL RESTRICT BETWEEN FUNCTION
RETURN BREAK GOTO REVERT BROWSE GRANT REVOKE BULK GROUP RIGHT BY HAVING ROLLBACK
CASCADE HOLDLOCK ROWCOUNT CASE IDENTITY ROWGUIDCOL CHECK IDENTITY_INSERT RULE
CHECKPOINT IDENTITYCOL SAVE CLOSE IF SCHEMA CLUSTERED IN SECURITYAUDIT COALESCE
INDEX SELECT COLLATE INNER SEMANTICKEYPHRASETABLE COLUMN INSERT
SEMANTICSIMILARITYDETAILSTABLE COMMIT INTERSECT SEMANTICSIMILARITYTABLE COMPUTE
INTO SESSION_USER CONSTRAINT IS SET CONTAINS JOIN SETUSER CONTAINSTABLE KEY
SHUTDOWN CONTINUE KILL SOME CONVERT LEFT STATISTICS CREATE LIKE SYSTEM_USER
CROSS LINENO TABLE CURRENT LOAD TABLESAMPLE CURRENT_DATE MERGE TEXTSIZE
CURRENT_TIME NATIONAL THEN CURRENT_TIMESTAMP NOCHECK TO CURRENT_USER NONCLUSTERED
TOP CURSOR NOT TRAN DATABASE NULL TRANSACTION DBCC NULLIF TRIGGER DEALLOCATE OF
TRUNCATE DECLARE OFF TRY_CONVERT DEFAULT OFFSETS TSEQUAL DELETE ON UNION DENY
OPEN UNIQUE DESC OPENDATASOURCE UNPIVOT DISK OPENQUERY UPDATE DISTINCT OPENROWSET
UPDATETEXT DISTRIBUTED OPENXML USE DOUBLE OPTION USER DROP OR VALUES DUMP ORDER
VARYING ELSE OUTER VIEW END OVER WAITFOR ERRLVL PERCENT WHEN ESCAPE PIVOT WHERE
EXCEPT PLAN WHILE EXEC PRECISION WITH EXECUTE PRIMARY WITHIN GROUP EXISTS PRINT
WRITETEXT EXIT PROC
""".split()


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


def invoke(cur, token):
    try:
        cur.execute("exec dbo.substitution %s", (token,))
        while cur.nextset():
            pass
        return None
    except Exception as exc:
        msg = str(exc)
        m = re.search(r"Could not find stored procedure '([^']+)'", msg)
        if m:
            return m.group(1)
        m = re.search(r"Incorrect syntax near '([^']+)'", msg)
        if m:
            return f"syntax:{m.group(1)}"
        return f"error:{msg[:120]}"


def main():
    seen = {}
    with connect() as conn:
        cur = conn.cursor()
        for token in KEYWORDS:
            out = invoke(cur, token)
            if out:
                seen[token] = out
    print(json.dumps(seen, indent=2, sort_keys=True))
    print("\n[inverse-interest]")
    for target in ["SELECT", "FROM", "WHERE", "INSERT", "EXEC", "EXECUTE", "CREATE", "DROP", "UNION"]:
        inv = [k for k, v in seen.items() if v == target]
        print(f"{target}: {inv}")


if __name__ == "__main__":
    main()
