#!/usr/bin/env python3
import os

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10168
USER = "x64_user"
PASS = "rztpwnx64"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=15, banner_timeout=15, auth_timeout=15, look_for_keys=False, allow_agent=False)
try:
    sftp = client.open_sftp()
    for remote, local in [
        ("/lib/x86_64-linux-gnu/libc.so.6", "/work/solve/attempt-codex-01/libc.so.6"),
        ("/lib64/ld-linux-x86-64.so.2", "/work/solve/attempt-codex-01/ld-linux-x86-64.so.2"),
    ]:
        sftp.get(remote, local)
        print(f"downloaded {remote} -> {local} size={os.path.getsize(local)}")
    sftp.close()
finally:
    client.close()
