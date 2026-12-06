#!/usr/bin/env python3
import os
import sys

import paramiko

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = int(os.environ.get("PORT", "10166"))
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS", "rztpwnx64")

script = sys.stdin.read()
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    host,
    port=port,
    username=user,
    password=password,
    look_for_keys=False,
    allow_agent=False,
    timeout=12,
    banner_timeout=12,
    auth_timeout=12,
)
stdin, stdout, stderr = client.exec_command(script, timeout=25, get_pty=False)
out = stdout.read().decode("utf-8", "replace")
err = stderr.read().decode("utf-8", "replace")
sys.stdout.write(out)
sys.stderr.write(err)
status = stdout.channel.recv_exit_status()
client.close()
sys.exit(status)
