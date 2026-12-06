#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-challenges.ringzer0ctf.com}"
PORT="${PORT:-10325}"
USER="${USER_NAME:-agent}"
PASS="${PASS:-agent}"

export SSHPASS="$PASS"

sshpass -e ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/dev/null \
  -o ConnectTimeout=10 \
  -o NumberOfPasswordPrompts=1 \
  -p "$PORT" "$USER@$HOST" 'sh -s' <<'REMOTE'
set -eu
echo "=== id ==="
id
echo "=== pwd/home ==="
pwd
ls -la "$HOME"
echo "=== uname ==="
uname -a
echo "=== env names ==="
env | sort | sed -n '1,80p'
echo "=== /home ==="
ls -la /home 2>/dev/null || true
echo "=== cwd recursive shallow ==="
find "$HOME" -maxdepth 3 -type f -o -type d 2>/dev/null | sort | sed -n '1,200p'
echo "=== interesting files ==="
find /home /tmp /var/tmp -maxdepth 4 \( -iname '*flag*' -o -iname '*vault*' -o -iname '*pass*' -o -perm -4000 \) -ls 2>/dev/null | sed -n '1,200p'
echo "=== sudo ==="
sudo -l 2>&1 || true
REMOTE
