#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10168
USER=x64_user
PASS=rztpwnx64

if ! command -v sshpass >/dev/null 2>&1; then
  echo "missing sshpass" >&2
  exit 2
fi

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/dev/null \
  -o ConnectTimeout=10 \
  -p "$PORT" "$USER@$HOST" 'bash -s' <<'REMOTE'
set -euo pipefail
echo "=== NONCE:RECON-168-CODEX-01 ==="
echo "=== id ==="; id
echo "=== uname ==="; uname -a
echo "=== pwd/home ==="; pwd; ls -la
echo "=== env interesting ==="; env | sort | sed -n "/USER=/p;/HOME=/p;/SHELL=/p;/PATH=/p"
echo "=== files home maxdepth2 ==="; find "$HOME" -maxdepth 2 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== level dirs ==="; ls -la /levels 2>/dev/null || true; find /levels -maxdepth 3 -printf "%M %u %g %s %p\n" 2>/dev/null | sort || true
echo "=== suid readable hints ==="; find / -xdev -perm -4000 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== flag-ish readable ==="; find / -xdev \( -iname "*flag*" -o -iname "*password*" -o -iname "*level4*" \) -printf "%M %u %g %s %p\n" 2>/dev/null | sort | head -200
REMOTE
