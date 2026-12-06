#!/usr/bin/env bash
set -euo pipefail
export HOST="${HOST:-challenges.ringzer0ctf.com}"
export PORT="${PORT:-10167}"
export USER_NAME="${USER_NAME:-x64_user}"
export PASS_WORD="${PASS_WORD:-rztpwnx64}"

python3 solve/attempt-codex-01/ssh_cmd.py <<'REMOTE'
set -eu
echo "=== challenge files ==="
ls -la /Challenges
echo "=== level3 ldd/readelf ==="
ldd /Challenges/level3 || true
readelf -n /lib/x86_64-linux-gnu/libc.so.6 | head -80 || true
/lib/x86_64-linux-gnu/libc.so.6 | head -1 || true
echo "=== chal3 homes/files ==="
getent passwd chal3 || true
ls -la /home/chal3 2>&1 || true
find / -xdev \( -name '*flag*' -o -name '.*flag*' \) -printf '%m %u %g %s %p\n' 2>/dev/null | head -100 || true
REMOTE
