#!/usr/bin/env python3
import os
import sys
import paramiko

if len(sys.argv) != 3:
    print(f"usage: {sys.argv[0]} REMOTE LOCAL", file=sys.stderr)
    raise SystemExit(2)

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = int(os.environ.get("PORT", "10167"))
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS_WORD", "rztpwnx64")

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=user, password=password, look_for_keys=False, allow_agent=False, timeout=10)
sftp = client.open_sftp()
remote, local = sys.argv[1], sys.argv[2]
size = sftp.stat(remote).st_size
done = 0
with sftp.open(remote, "rb") as rf, open(local, "wb") as lf:
    while True:
        chunk = rf.read(65536)
        if not chunk:
            break
        lf.write(chunk)
        done += len(chunk)
        if done % (1024 * 1024) < 65536:
            print(f"{done}/{size}", file=sys.stderr)
sftp.close()
client.close()
