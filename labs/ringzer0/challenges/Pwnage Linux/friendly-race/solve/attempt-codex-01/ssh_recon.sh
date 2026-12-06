#!/usr/bin/env bash
set -euo pipefail

host=challenges.ringzer0ctf.com
port=10180
user=pwnage_x86_64
pass='m86e99Q230W701L'

ssh_opts=(
  -p "$port"
  -o StrictHostKeyChecking=no
  -o UserKnownHostsFile=/tmp/ringzer0-friendly-race-known-hosts
  -o LogLevel=ERROR
  -o ConnectTimeout=15
)

remote_cmd='
set -eu
echo "=== id ==="; id
echo "=== pwd/home ==="; pwd; ls -la
echo "=== parent dirs ==="; ls -la /home; find /home -maxdepth 2 -ls 2>/dev/null | head -200
echo "=== writable tmp ==="; ls -ld /tmp /var/tmp /dev/shm
echo "=== local files ==="; find . -maxdepth 3 -type f -o -type l -o -type d | sort
echo "=== suid nearby ==="; find / -perm -4000 -type f -ls 2>/dev/null | sort -k11
echo "=== sgid nearby ==="; find / -perm -2000 -type f -ls 2>/dev/null | sort -k11 | head -100
echo "=== proc basics ==="; uname -a; ps auxww | head -80
'

if command -v sshpass >/dev/null 2>&1; then
  sshpass -p "$pass" ssh "${ssh_opts[@]}" "$user@$host" "$remote_cmd"
else
  printf 'sshpass missing\n' >&2
  exit 127
fi
