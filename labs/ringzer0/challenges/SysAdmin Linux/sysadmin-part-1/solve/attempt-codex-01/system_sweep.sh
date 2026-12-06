#!/usr/bin/env bash
set -u

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd='
echo "=== hostname/kernel ==="
cat /etc/hostname /proc/version 2>&1 || true
echo "=== trinity/challenger owned outside /home ==="
find / -xdev \( -user trinity -o -group trinity -o -group challenger \) -printf "%m %u %g %p\n" 2>/dev/null | sort | head -300
echo "=== readable backup-ish files ==="
find / -xdev -type f -readable \( -iname "*shadow*" -o -iname "*passwd*" -o -iname "*.bak" -o -iname "*backup*" -o -iname "*save*" -o -iname "*.old" -o -iname "*.txt" -o -iname "*password*" -o -iname "*pass*" \) -printf "%m %u %g %p\n" 2>/dev/null | sort | head -300
echo "=== world writable dirs/files ==="
find / -xdev \( -perm -0002 -o -perm -0020 \) -printf "%m %u %g %p\n" 2>/dev/null | sort | head -300
echo "=== cron/systemd readable ==="
for p in /etc/crontab /etc/cron.d /etc/cron.daily /etc/systemd/system /lib/systemd/system /var/spool/cron /var/spool/cron/crontabs; do
  echo "--- $p"; ls -la "$p" 2>&1 || true; find "$p" -maxdepth 2 -type f -readable -print -exec cat {} \; 2>/dev/null | head -400 || true
done
echo "=== /opt /srv /var/www /tmp listings ==="
for p in /opt /srv /var/www /tmp /var/tmp /var/backups; do
  echo "--- $p"; find "$p" -maxdepth 3 -printf "%m %u %g %p\n" 2>/dev/null | sort | head -200 || true
done
'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" "$remote_cmd"
