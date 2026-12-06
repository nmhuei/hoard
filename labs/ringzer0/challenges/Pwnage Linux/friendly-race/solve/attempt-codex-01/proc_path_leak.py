#!/usr/bin/env python3
import shlex
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"
CMD = r"""
set +e
prefix=/home/pwnage_x86_64/tmp
for p in /proc/[0-9]*; do
  for x in cwd root exe; do
    t=$(readlink "$p/$x" 2>/dev/null) || continue
    case "$t" in "$prefix"/*) echo "$p/$x -> $t";; esac
  done
  for f in "$p"/fd/*; do
    t=$(readlink "$f" 2>/dev/null) || continue
    case "$t" in "$prefix"/*) echo "$f -> $t";; esac
  done
done | /bin/head -200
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
