#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10080
USER=level4
PASS='VHDY2pdYVyXi08kupbos'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/dev/null \
  -o PreferredAuthentications=password \
  -o PubkeyAuthentication=no \
  -o LogLevel=ERROR \
  -p "$PORT" "$USER@$HOST" 'python2 - <<'"'"'PY'"'"'
import subprocess
cmd = [
    "gdb", "-q", "--batch",
    "-ex", "run",
    "-ex", "info proc mappings",
    "-ex", "x/8i 0xb7e1feb0",
    "-ex", "x/8xb 0xb7e1feb0",
    "--args", "/levels/level4", "AAAA",
]
subprocess.call(cmd, env={})
PY'
