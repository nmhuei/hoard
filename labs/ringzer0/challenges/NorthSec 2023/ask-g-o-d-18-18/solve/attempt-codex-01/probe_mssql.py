#!/usr/bin/env python3
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HOST = os.environ.get("MSSQL_HOST", "challenges.ringzer0ctf.com")
PORT = os.environ.get("MSSQL_PORT", "10376")
USER = os.environ.get("MSSQL_USER", "worker")
PASSWORD = os.environ.get("MSSQL_PASSWORD", "NorthSec2023!")


def run_sql(label, sql):
    with tempfile.NamedTemporaryFile("w", suffix=".sql", delete=False) as f:
        f.write("SET NOCOUNT ON;\n")
        f.write(sql.rstrip() + "\n")
        path = f.name
    cmd = [
        "python3",
        str(Path(__file__).resolve().parent / "pydeps" / "bin" / "mssqlclient.py"),
        f"{USER}:{PASSWORD}@{HOST}",
        "-port",
        PORT,
        "-file",
        path,
    ]
    print(f"\n===== {label} =====")
    print(sql.strip())
    try:
        env = os.environ.copy()
        deps = Path(__file__).resolve().parent / "pydeps"
        env["PYTHONPATH"] = str(deps) + os.pathsep + env.get("PYTHONPATH", "")
        cp = subprocess.run(cmd, text=True, capture_output=True, timeout=30, env=env)
    finally:
        try:
            os.unlink(path)
        except FileNotFoundError:
            pass
    print(cp.stdout)
    if cp.stderr:
        print("STDERR:")
        print(cp.stderr)
    print(f"exit={cp.returncode}")


def main():
    queries = [
        (
            "identity",
            """
SELECT @@VERSION AS version;
SELECT SYSTEM_USER AS system_user, USER_NAME() AS user_name, DB_NAME() AS db_name, ORIGINAL_LOGIN() AS original_login;
SELECT name FROM sys.databases ORDER BY name;
""",
        ),
        (
            "objects",
            """
USE god;
SELECT DB_NAME() AS db_name, USER_NAME() AS user_name;
SELECT s.name AS schema_name, o.name AS object_name, o.type_desc
FROM sys.objects o JOIN sys.schemas s ON s.schema_id=o.schema_id
ORDER BY s.name, o.name;
SELECT p.name, p.type_desc, OBJECT_SCHEMA_NAME(p.object_id) AS schema_name, OBJECT_NAME(p.object_id) AS proc_name, p.parameter_id, p.max_length
FROM sys.parameters p
WHERE p.object_id = OBJECT_ID(N'[dbo].[GetWorkerProperty]')
ORDER BY p.parameter_id;
EXEC sp_helptext N'[dbo].[GetWorkerProperty]';
""",
        ),
        (
            "permissions",
            """
USE god;
SELECT * FROM fn_my_permissions(NULL, 'DATABASE');
SELECT * FROM fn_my_permissions('[dbo].[GetWorkerProperty]', 'OBJECT');
SELECT HAS_PERMS_BY_NAME('[dbo].[GetWorkerProperty]', 'OBJECT', 'EXECUTE') AS can_execute;
""",
        ),
        (
            "call_no_args",
            """
USE god;
EXEC [dbo].[GetWorkerProperty];
""",
        ),
        (
            "call_common_strings",
            """
USE god;
EXEC [dbo].[GetWorkerProperty] 'flag';
EXEC [dbo].[GetWorkerProperty] 'FLAG';
EXEC [dbo].[GetWorkerProperty] 'password';
EXEC [dbo].[GetWorkerProperty] 'secret';
EXEC [dbo].[GetWorkerProperty] 'worker';
EXEC [dbo].[GetWorkerProperty] '*';
""",
        ),
    ]
    for label, sql in queries:
        run_sql(label, sql)


if __name__ == "__main__":
    main()
