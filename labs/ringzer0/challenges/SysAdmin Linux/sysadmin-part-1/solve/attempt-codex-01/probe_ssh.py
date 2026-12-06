#!/usr/bin/env python3
import os
import pexpect
import sys

host = "challenges.ringzer0ctf.com"
port = "10089"
user = "morpheus"
password = "VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd = r'''
set -eu
echo "=== id ==="
id
echo "=== pwd ==="
pwd
echo "=== home listing ==="
ls -la "$HOME"
echo "=== users/passwd names ==="
awk -F: '{print $1 ":" $3 ":" $6 ":" $7}' /etc/passwd
echo "=== trinity candidates under /home ==="
find /home \( -maxdepth 3 -iname "*trinity*" -o -user trinity \) 2>/dev/null | sed -n "1,120p"
echo "=== readable obvious files in /home ==="
find /home -maxdepth 3 -type f -readable 2>/dev/null | sed -n "1,200p"
echo "=== morpheus sudo ==="
sudo -n -l 2>&1 || true
echo "=== suid files likely relevant ==="
find / -xdev -perm -4000 -type f 2>/dev/null | sort
'''

cmd = [
    "ssh",
    "-tt",
    "-o", "StrictHostKeyChecking=no",
    "-o", "UserKnownHostsFile=/tmp/rz_known_hosts",
    "-o", "ConnectTimeout=15",
    "-p", port,
    f"{user}@{host}",
    "bash", "-lc", repr(remote_cmd),
]

child = pexpect.spawn(cmd[0], cmd[1:], encoding="utf-8", timeout=25)
child.logfile_read = sys.stdout
while True:
    idx = child.expect([
        r"(?i)password:",
        r"(?i)are you sure you want to continue connecting",
        pexpect.EOF,
        pexpect.TIMEOUT,
    ])
    if idx == 0:
        child.sendline(password)
    elif idx == 1:
        child.sendline("yes")
    elif idx == 2:
        sys.exit(child.exitstatus or 0)
    else:
        print("\n[TIMEOUT]", file=sys.stderr)
        child.close(force=True)
        sys.exit(124)
