#!/usr/bin/env python3
import os
import sys

import paramiko

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = int(os.environ.get("PORT", "10166"))
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS", "rztpwnx64")
remote = sys.argv[1]
local = sys.argv[2]

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=user, password=password, look_for_keys=False, allow_agent=False, timeout=12)
sftp = client.open_sftp()
sftp.get(remote, local)
sftp.close()
client.close()
