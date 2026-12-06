#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-challenges.ringzer0ctf.com}"
PORT="${PORT:-10167}"
USER="${USER_NAME:-x64_user}"
PASS="${PASS_WORD:-rztpwnx64}"

export HOST PORT USER_NAME="$USER" PASS_WORD="$PASS"
python3 solve/attempt-codex-01/ssh_cmd.py <<'REMOTE'
set -eu
echo "=== identity ==="
id
whoami
pwd
echo "=== uname ==="
uname -a
echo "=== home listing ==="
ls -la
echo "=== parent dirs ==="
ls -la /home || true
ls -la /home/x64_user || true
echo "=== obvious files ==="
find /home/x64_user -maxdepth 3 -type f -printf '%m %u %g %s %p\n' 2>/dev/null | sort || true
echo "=== suid sgid likely ==="
find / -xdev \( -perm -4000 -o -perm -2000 \) -printf '%m %u %g %p\n' 2>/dev/null | sort || true
echo "=== capabilities ==="
command -v getcap >/dev/null 2>&1 && getcap -r / 2>/dev/null || true
echo "=== writable interesting ==="
find /home /tmp /var/tmp -maxdepth 3 \( -type d -o -type f \) -writable -printf '%m %u %g %p\n' 2>/dev/null | head -200 || true
REMOTE
