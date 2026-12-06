#!/usr/bin/env bash
set -euo pipefail

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd='
set -eu
echo "=== id ==="
id
echo "=== pwd ==="
pwd
echo "=== home listing ==="
ls -la "$HOME"
echo "=== users/passwd names ==="
awk -F: "{print \$1 \":\" \$3 \":\" \$6 \":\" \$7}" /etc/passwd
echo "=== trinity candidates under /home ==="
find /home -maxdepth 3 -iname "*trinity*" -o -user trinity 2>/dev/null | sed -n "1,120p"
echo "=== readable obvious files in /home ==="
find /home -maxdepth 3 -type f -readable 2>/dev/null | sed -n "1,200p"
echo "=== morpheus sudo ==="
sudo -n -l 2>&1 || true
echo "=== suid files likely relevant ==="
find / -xdev -perm -4000 -type f 2>/dev/null | sort
'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" "$remote_cmd"
