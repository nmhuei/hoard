#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10148
USER=morpheus
PASS='VNZDDLq2x9qXCzVdABbR1HOtz'

mkdir -p backups
for f in \
  776d27d2a429e63bbc3cb29183417bb2 \
  3dab3277410dddca016834f91d172027 \
  ca584b15ae397a9ad45b1ff267b55796 \
  c074fa6ec17bb35e168366c43cf4cd19
do
  sshpass -p "$PASS" scp \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o LogLevel=ERROR \
    -o PreferredAuthentications=password \
    -o PubkeyAuthentication=no \
    -P "$PORT" "$USER@$HOST:/backup/$f" "backups/$f"
done

ls -l backups
sha256sum backups/*
file backups/*
