#!/usr/bin/env python3
import os
import shlex
import sys
import paramiko

if len(sys.argv) != 2:
    raise SystemExit("usage: upload_run_named.py <local-binary>")

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"
local = sys.argv[1]
remote = "/home/pwnage_x86_64/tmp/" + os.path.basename(local)

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=20,
               banner_timeout=20, auth_timeout=20, look_for_keys=False, allow_agent=False)
sftp = client.open_sftp()
sftp.put(local, remote)
sftp.chmod(remote, 0o755)
sftp.close()
stdin, stdout, stderr = client.exec_command("bash -lc " + shlex.quote(remote), timeout=30)
print(stdout.read().decode("utf-8", "replace"), end="")
err = stderr.read().decode("utf-8", "replace")
if err:
    print("=== stderr ===")
    print(err, end="")
print("exit", stdout.channel.recv_exit_status())
client.close()
