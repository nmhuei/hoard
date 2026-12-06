#!/usr/bin/env bash
set -u

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"

remote_cmd='
echo "=== shell/env builtins ==="
echo "USER=$USER HOME=$HOME SHELL=$SHELL PATH=$PATH PWD=$PWD"
echo "=== command availability ==="
for c in pwd echo ls cat grep find awk sed id whoami sudo python python3 perl bash sh env more less vi nano strings; do
  printf "%s => " "$c"
  command -v "$c" 2>&1 || true
done
echo "=== builtin pwd ==="
pwd || true
echo "=== /bin and /usr/bin perms sample ==="
for f in /bin/ls /usr/bin/id /bin/cat /usr/bin/find /usr/bin/sudo /bin/bash /bin/sh; do
  echo "--- $f"
  ls -l "$f" 2>&1 || true
done
echo "=== home via shell globs ==="
echo "$HOME"/.* "$HOME"/*
echo "=== ls variants ==="
ls -la 2>&1 || true
/bin/ls -la 2>&1 || true
echo "=== readable files quick ==="
cat .profile .bashrc .bash_history README flag password trinity 2>&1 || true
'

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" "$remote_cmd"
