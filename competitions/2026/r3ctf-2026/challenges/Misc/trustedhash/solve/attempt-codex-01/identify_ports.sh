#!/usr/bin/env bash
set -euo pipefail
host=challenge.ctf2026.r3kapig.com
for port in 30976 30388; do
  echo "--- raw $port"
  /Users/jeromequeck/CTF/toolkit/run-timeout 5 bash -lc "exec 3<>/dev/tcp/$host/$port; dd bs=1 count=80 <&3 2>/dev/null | xxd -g1" || true
  echo "--- ssh try $port"
  /Users/jeromequeck/CTF/toolkit/run-timeout 5 ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o BatchMode=yes -p "$port" root@$host true 2>&1 | head -20 || true
  echo
done
