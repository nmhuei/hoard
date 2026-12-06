#!/usr/bin/env python3
import shlex
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"
CMD = r"""
set +e
cd /home/pwnage_x86_64
command -v strace
strace -f -e trace=chdir,openat,getdents64,unlink ./racedata 2>&1 | /bin/head -120
echo status:${PIPESTATUS[0]}
"""

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=20,
               banner_timeout=20, auth_timeout=20, look_for_keys=False, allow_agent=False)
stdin, stdout, stderr = client.exec_command("bash -lc " + shlex.quote(CMD), timeout=30)
print(stdout.read().decode("utf-8", "replace"), end="")
err = stderr.read().decode("utf-8", "replace")
if err:
    print("=== stderr ===")
    print(err, end="")
print("exit", stdout.channel.recv_exit_status())
client.close()
