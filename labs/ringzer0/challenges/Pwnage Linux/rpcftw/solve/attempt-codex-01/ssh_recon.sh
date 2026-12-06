#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-challenges.ringzer0ctf.com}"
PORT="${PORT:-10182}"
USER="${USER:-rpc}"
PASS="${PASS:-rpc}"

REMOTE='
set +e
echo "== id =="; id
echo "== uname =="; uname -a
echo "== pwd/home =="; pwd; ls -la
echo "== env =="; env | sort
echo "== sudo =="; sudo -n -l 2>&1
echo "== passwd rpc-ish =="; getent passwd | egrep "rpc|nfs|statd|daemon|nobody" || true
echo "== groups/files =="; find /home /tmp /var/tmp -maxdepth 3 -type f -o -type d 2>/dev/null | sort | sed -n "1,240p"
echo "== suid likely =="; find / -perm -4000 -type f -exec ls -la {} + 2>/dev/null | sort
echo "== caps =="; getcap -r / 2>/dev/null
echo "== rpc processes =="; ps auxww | egrep "rpc|nfs|portmap|mount|statd" | grep -v egrep
echo "== rpcinfo =="; command -v rpcinfo && rpcinfo -p 127.0.0.1 2>&1 || true
echo "== mounts/exports =="; mount; cat /etc/exports 2>/dev/null; showmount -e 127.0.0.1 2>&1 || true
echo "== readable flag names =="; find / -xdev \( -iname "*flag*" -o -iname "*passwd*" \) -ls 2>/dev/null | sed -n "1,160p"
'

if command -v sshpass >/dev/null 2>&1; then
  exec sshpass -p "$PASS" ssh \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o PreferredAuthentications=password \
    -o PubkeyAuthentication=no \
    -p "$PORT" "$USER@$HOST" "$REMOTE"
fi

echo "sshpass missing" >&2
exit 127
