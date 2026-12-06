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
  -p "$PORT" "$USER@$HOST" 'ldd /levels/level4; python2 - <<'"'"'PY'"'"'
import ctypes
libc = ctypes.CDLL("libc.so.6")
for name in ["system","exit","read","write"]:
    f = getattr(libc, name)
    print(name, hex(ctypes.cast(f, ctypes.c_void_p).value))
PY'
