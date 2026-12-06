#!/usr/bin/env bash
set -u

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd='
echo "=== /etc/passwd ==="
cat /etc/passwd 2>&1 || true
echo "=== /etc/shadow ==="
cat /etc/shadow 2>&1 || true
echo "=== /etc/group ==="
cat /etc/group 2>&1 || true
echo "=== home dirs perms ==="
ls -la /home 2>&1 || true
for d in /home/*; do
  echo "--- $d"
  ls -la "$d" 2>&1 || true
done
echo "=== interesting world readable under /home maxdepth 4 ==="
find /home -maxdepth 4 -type f -readable -printf "%m %u %g %p\n" 2>&1 | sort || true
echo "=== interesting names under / maxdepth 3 ==="
find / -xdev -maxdepth 3 \( -iname "*trinity*" -o -iname "*password*" -o -iname "*pass*" -o -iname "*flag*" -o -iname "*matrix*" \) -printf "%m %u %g %p\n" 2>/dev/null | sort | sed -n "1,200p" || true
'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" "$remote_cmd"
