#!/usr/bin/env bash
set -euo pipefail

KEY=oracle_id_rsa
chmod 600 "$KEY"
mkdir -p oracle_files
for f in flag.txt encflag.txt.enc .profile .bashrc; do
  scp -i "$KEY" \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o LogLevel=ERROR \
    -o PreferredAuthentications=publickey \
    -P 10148 "oracle@challenges.ringzer0ctf.com:/home/oracle/$f" "oracle_files/$(basename "$f")" || true
done
ls -l oracle_files
for f in oracle_files/*; do
  echo "--- $f"
  file "$f"
  xxd -g1 "$f" | head -20
  strings -a "$f" | head -20
done
