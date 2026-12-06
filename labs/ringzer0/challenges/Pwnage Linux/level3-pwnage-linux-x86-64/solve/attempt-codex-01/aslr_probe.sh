#!/usr/bin/env bash
set -euo pipefail
export HOST="${HOST:-challenges.ringzer0ctf.com}"
export PORT="${PORT:-10167}"
export USER_NAME="${USER_NAME:-x64_user}"
export PASS_WORD="${PASS_WORD:-rztpwnx64}"

python3 solve/attempt-codex-01/ssh_cmd.py <<'REMOTE'
set -eu
cat /proc/sys/kernel/randomize_va_space
for i in 1 2 3 4 5 6 7 8; do
  ldd /Challenges/level3 | grep libc.so.6
done
REMOTE
