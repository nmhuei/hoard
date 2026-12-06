#!/usr/bin/env python3
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
USER = "level2"
PASSWORD = "TJyK9lJwZrgqc8nIIF6o"

c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(HOST, port=PORT, username=USER, password=PASSWORD, timeout=12)
for cmd in [
    "cat /levels/level2.c",
    "/levels/level2 </dev/null 2>&1 | head",
]:
    stdin, stdout, stderr = c.exec_command(cmd, timeout=10)
    out = stdout.read().decode("latin-1", "replace")
    err = stderr.read().decode("latin-1", "replace")
    print("###", cmd)
    print(out, end="" if out.endswith("\n") else "\n")
    if err:
        print("### STDERR")
        print(err, end="" if err.endswith("\n") else "\n")
c.close()
