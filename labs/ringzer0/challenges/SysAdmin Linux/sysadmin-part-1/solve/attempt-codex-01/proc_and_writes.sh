#!/usr/bin/env bash
set -u

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd='
echo "=== self status ==="
cat /proc/self/status 2>&1 || true
echo "=== mounts ==="
cat /proc/mounts 2>&1 | head -80 || true
echo "=== writable candidate dirs ==="
for d in /tmp /var/tmp /dev/shm /home/morpheus /usr/local/bin /usr/local/sbin /var/www /opt /srv; do
  echo "--- $d"
  ls -ld "$d" 2>&1 || true
  touch "$d/.morpheus_write_test" 2>&1 && echo writable && rm -f "$d/.morpheus_write_test" || true
done
echo "=== processes visible ==="
ps auxww 2>&1 | head -120 || true
echo "=== sshd config readable ==="
cat /etc/ssh/sshd_config /etc/ssh/sshd_config.d/* 2>&1 | head -300 || true
echo "=== pam readable ==="
for f in /etc/pam.d/sshd /etc/pam.d/su /etc/pam.d/common-auth /etc/pam.d/common-account; do echo "--- $f"; cat "$f" 2>&1 || true; done
'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" "$remote_cmd"
