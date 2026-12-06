#!/usr/bin/env bash
set -euo pipefail
export HOST="${HOST:-challenges.ringzer0ctf.com}"
export PORT="${PORT:-10167}"
export USER_NAME="${USER_NAME:-x64_user}"
export PASS_WORD="${PASS_WORD:-rztpwnx64}"

python3 solve/attempt-codex-01/ssh_cmd.py <<'REMOTE' | base64 -d > solve/attempt-codex-01/libc.so.6
python3 - <<'PY'
import base64
with open('/lib/x86_64-linux-gnu/libc.so.6', 'rb') as f:
    while True:
        b = f.read(57 * 1024)
        if not b:
            break
        print(base64.b64encode(b).decode())
PY
REMOTE
