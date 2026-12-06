#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-challenges.ringzer0ctf.com}"
PORT="${PORT:-10166}"
USER="${USER_NAME:-x64_user}"
PASS="${PASS:-rztpwnx64}"

SSH_OPTS=(
  -p "$PORT"
  -o StrictHostKeyChecking=no
  -o UserKnownHostsFile=/dev/null
  -o ConnectTimeout=10
  -o PreferredAuthentications=password
  -o PubkeyAuthentication=no
  -o LogLevel=ERROR
)

remote_script='
set +e
echo "=== id ==="; id
echo "=== uname ==="; uname -a
echo "=== pwd/home ==="; pwd; echo "$HOME"; ls -la "$HOME"
echo "=== cwd tree shallow ==="; find "$HOME" -maxdepth 2 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== interesting root dirs ==="; ls -la /; ls -la /home 2>/dev/null
echo "=== passwd users ==="; awk -F: "{print \$1\":\"\$3\":\"\$4\":\"\$6\":\"\$7}" /etc/passwd
echo "=== sudo/caps/suid ==="; sudo -l 2>&1; getcap -r / 2>/dev/null | head -100
find / -perm -4000 -type f -printf "%M %u %g %p\n" 2>/dev/null | sort
echo "=== writable paths ==="; find / -writable -type d -maxdepth 3 -printf "%M %u %g %p\n" 2>/dev/null | sort | head -200
echo "=== cron/processes ==="; ps auxww; ls -la /etc/cron* 2>/dev/null; cat /etc/crontab 2>/dev/null
echo "=== candidate flags ==="; find / -iname "*flag*" -o -iname "*pass*" 2>/dev/null | head -200
'

if command -v sshpass >/dev/null 2>&1; then
  sshpass -p "$PASS" ssh "${SSH_OPTS[@]}" "$USER@$HOST" "$remote_script"
else
  echo "sshpass missing" >&2
  exit 127
fi
