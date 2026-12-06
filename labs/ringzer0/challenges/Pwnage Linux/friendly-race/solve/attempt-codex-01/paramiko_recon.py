#!/usr/bin/env python3
import paramiko
import shlex

HOST = "challenges.ringzer0ctf.com"
PORT = 10180
USER = "pwnage_x86_64"
PASS = "m86e99Q230W701L"

REMOTE_CMD = r"""
set -eu
echo "=== id ==="; id
echo "=== pwd/home ==="; pwd; ls -la
echo "=== parent dirs ==="; ls -la /home; find /home -maxdepth 2 -ls 2>/dev/null | head -200
echo "=== writable tmp ==="; ls -ld /tmp /var/tmp /dev/shm
echo "=== local files ==="; find . \( -type f -o -type l -o -type d \) -maxdepth 3 -print 2>/dev/null | sort
echo "=== suid nearby ==="; find / -perm -4000 -type f -ls 2>/dev/null | sort -k11
echo "=== sgid nearby ==="; find / -perm -2000 -type f -ls 2>/dev/null | sort -k11 | head -100
echo "=== proc basics ==="; uname -a; ps auxww | head -80
"""

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    HOST,
    port=PORT,
    username=USER,
    password=PASS,
    timeout=20,
    banner_timeout=20,
    auth_timeout=20,
    look_for_keys=False,
    allow_agent=False,
)
stdin, stdout, stderr = client.exec_command("bash -lc " + shlex.quote(REMOTE_CMD), timeout=60)
out = stdout.read().decode("utf-8", "replace")
err = stderr.read().decode("utf-8", "replace")
code = stdout.channel.recv_exit_status()
print(out, end="")
if err:
    print("=== stderr ===")
    print(err, end="")
print(f"=== exit {code} ===")
client.close()
raise SystemExit(code)
