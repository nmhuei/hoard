#!/usr/bin/env python3
import os

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10168
USER = "x64_user"
PASS = "rztpwnx64"

local = "/work/solve/attempt-codex-01/level4.bin"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    HOST,
    port=PORT,
    username=USER,
    password=PASS,
    timeout=15,
    banner_timeout=15,
    auth_timeout=15,
    look_for_keys=False,
    allow_agent=False,
)
try:
    sftp = client.open_sftp()
    sftp.get("/Challenges/level4", local)
    sftp.close()
finally:
    client.close()
os.chmod(local, 0o755)
print(f"downloaded {local} size={os.path.getsize(local)}")
