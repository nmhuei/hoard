#!/usr/bin/env python3
import os
import paramiko

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = int(os.environ.get("PORT", "10167"))
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS_WORD", "rztpwnx64")

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=user, password=password, look_for_keys=False, allow_agent=False, timeout=10)
sftp = client.open_sftp()
for src, dst in [
    ("/lib/x86_64-linux-gnu/libc.so.6", "solve/attempt-codex-01/libc.so.6"),
    ("/lib64/ld-linux-x86-64.so.2", "solve/attempt-codex-01/ld-linux-x86-64.so.2"),
]:
    sftp.get(src, dst)
sftp.close()
client.close()
