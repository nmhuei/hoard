#!/usr/bin/env bash
set -euo pipefail

host="${1:-challenges.ringzer0ctf.com}"
port="${2:-10252}"
user="${3:-cat}"
pass="${4:-cat}"

cmd='
set -eu
echo "=== whoami/id/host ==="
whoami
id
hostname
pwd
echo "=== env interesting ==="
env | sort | sed -n "1,120p"
echo "=== home listing ==="
ls -la
echo "=== recursive shallow ==="
find . -maxdepth 4 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== common flag paths ==="
find /home /tmp /var/tmp -maxdepth 5 \( -iname "*flag*" -o -iname "*cat*" -o -iname "*.txt" -o -iname ".*" \) -printf "%M %u %g %s %p\n" 2>/dev/null | sort | head -300
'

if command -v sshpass >/dev/null 2>&1; then
  SSHPASS="$pass" sshpass -e ssh \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o PreferredAuthentications=password \
    -o PubkeyAuthentication=no \
    -p "$port" "$user@$host" "$cmd"
else
  echo "sshpass not installed" >&2
  exit 127
fi
