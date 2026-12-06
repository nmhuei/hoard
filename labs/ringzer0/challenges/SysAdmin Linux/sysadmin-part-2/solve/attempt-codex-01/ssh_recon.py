#!/usr/bin/env python3
import os
import pty
import select
import subprocess
import sys
import time

PASS = "VNZDDLq2x9qXCzVdABbR1HOtz"

remote = r"""set -eu
echo "=== ID ==="
id
echo "=== HOST ==="
hostname
uname -a
echo "=== USERS ==="
grep -E '^(morpheus|architect|root):' /etc/passwd || true
echo "=== HOME LIST ==="
ls -la /home || true
ls -la ~ || true
echo "=== MORPHEUS FILES ==="
find ~ -maxdepth 4 -type f -ls 2>/dev/null | sort -k11 || true
echo "=== TEXT SNIPPETS ==="
find ~ -maxdepth 4 -type f -readable 2>/dev/null | while read -r f; do
  case "$f" in
    *authorized_keys|*known_hosts) continue ;;
  esac
  echo "--- $f"
  sed -n '1,100p' "$f" 2>/dev/null || true
done
echo "=== SUDO ==="
sudo -n -l 2>&1 || true
echo "=== SUID ==="
find / -perm -4000 -type f -ls 2>/dev/null | sort -k11 || true
echo "=== INTERESTING NAMES ==="
find / -xdev \( -iname '*architect*' -o -iname '*password*' -o -iname '*passwd*' -o -iname '*backup*' -o -iname '*flag*' -o -iname '*part*' \) -ls 2>/dev/null | head -300 || true
echo "=== READABLE HINT FILES ==="
find /tmp /var/tmp /opt /srv /var/www /backup /backups -maxdepth 5 -type f -readable -ls 2>/dev/null || true
"""

cmd = [
    "ssh",
    "-tt",
    "-o", "StrictHostKeyChecking=no",
    "-o", "UserKnownHostsFile=/dev/null",
    "-o", "LogLevel=ERROR",
    "-o", "PreferredAuthentications=password",
    "-o", "PubkeyAuthentication=no",
    "-p", "10148",
    "morpheus@challenges.ringzer0ctf.com",
    "bash -s",
]

master, slave = pty.openpty()
proc = subprocess.Popen(cmd, stdin=slave, stdout=slave, stderr=slave, close_fds=True)
os.close(slave)

buf = b""
sent_pass = False
sent_script = False
deadline = time.time() + 120
while time.time() < deadline:
    if proc.poll() is not None:
        break
    ready, _, _ = select.select([master], [], [], 0.2)
    if not ready:
        continue
    data = os.read(master, 4096)
    if not data:
        break
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    buf += data.lower()
    if not sent_pass and b"password:" in buf:
        os.write(master, (PASS + "\r").encode())
        sent_pass = True
        buf = b""
    elif sent_pass and not sent_script and (b"$ " in buf or b"# " in buf or b"\r\n" in buf):
        os.write(master, remote.encode() + b"\nexit\n")
        sent_script = True

if proc.poll() is None:
    proc.terminate()
    time.sleep(1)
    if proc.poll() is None:
        proc.kill()
sys.exit(proc.returncode or 0)
