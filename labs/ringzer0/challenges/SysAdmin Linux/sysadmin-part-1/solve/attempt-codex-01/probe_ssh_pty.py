#!/usr/bin/env python3
import os
import pty
import select
import subprocess
import sys
import time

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

argv = [
    "ssh",
    "-tt",
    "-o", "StrictHostKeyChecking=no",
    "-o", "UserKnownHostsFile=/tmp/rz_known_hosts",
    "-o", "ConnectTimeout=15",
    "-p", port,
    f"{user}@{host}",
    "bash", "-lc", repr(remote_cmd),
]

master, slave = pty.openpty()
proc = subprocess.Popen(argv, stdin=slave, stdout=slave, stderr=slave, close_fds=True)
os.close(slave)

buf = ""
password_sends = 0
sent_yes = False
deadline = time.time() + 60

try:
    while True:
        if time.time() > deadline:
            print("\n[TIMEOUT]", file=sys.stderr)
            proc.kill()
            sys.exit(124)
        r, _, _ = select.select([master], [], [], 0.2)
        if master in r:
            try:
                data = os.read(master, 4096).decode("utf-8", errors="replace")
            except OSError:
                break
            if not data:
                break
            sys.stdout.write(data)
            sys.stdout.flush()
            buf = (buf + data)[-1000:]
            low = buf.lower()
            if "are you sure you want to continue connecting" in low and not sent_yes:
                os.write(master, b"yes\n")
                sent_yes = True
            if "password:" in low and password_sends < 5:
                os.write(master, (password + "\n").encode())
                password_sends += 1
                buf = ""
        if proc.poll() is not None:
            break
finally:
    try:
        os.close(master)
    except OSError:
        pass

sys.exit(proc.wait())
