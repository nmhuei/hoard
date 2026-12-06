#!/usr/bin/env bash
set -u

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd='
for f in /etc/passwd- /var/backups/dpkg.statoverride.0 /var/backups/dpkg.statoverride.1.gz /var/backups/dpkg.status.0 /var/www/index.php; do
  echo "=== $f ==="
  ls -l "$f" 2>&1 || true
  case "$f" in
    *.gz) gzip -dc "$f" 2>&1 | grep -Ei "morpheus|trinity|neo|architect|oracle|cypher|passwd|shadow|sudo|su|cat|sed|id|www|password|ringzer0|flag" || true ;;
    *) cat "$f" 2>&1 | grep -Ei "morpheus|trinity|neo|architect|oracle|cypher|passwd|shadow|sudo|su|cat|sed|id|www|password|ringzer0|flag" || true ;;
  esac
done
echo "=== statoverride current ==="
cat /var/lib/dpkg/statoverride 2>&1 || true
echo "=== capability files ==="
getcap -r / 2>/dev/null || true
'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" "$remote_cmd"
