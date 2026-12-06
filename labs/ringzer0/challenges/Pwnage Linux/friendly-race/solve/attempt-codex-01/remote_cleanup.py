#!/usr/bin/env python3
import shlex
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"
CMD = r"pkill -u pwnage_x86_64 -f '/home/pwnage_x86_64/tmp/rw|racedata' 2>/dev/null || true; ps -u pwnage_x86_64 -o pid,cmd"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, port=PORT, username=USER, password=PASS, timeout=20,
               banner_timeout=20, auth_timeout=20, look_for_keys=False, allow_agent=False)
stdin, stdout, stderr = client.exec_command("bash -lc " + shlex.quote(CMD), timeout=20)
print(stdout.read().decode("utf-8", "replace"), end="")
err = stderr.read().decode("utf-8", "replace")
if err:
    print(err, end="")
print("exit", stdout.channel.recv_exit_status())
client.close()
