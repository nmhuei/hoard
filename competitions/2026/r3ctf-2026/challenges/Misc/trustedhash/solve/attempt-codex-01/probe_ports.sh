#!/usr/bin/env bash
set -euo pipefail
host=challenge.ctf2026.r3kapig.com
for port in 30976 30388 31465 30916; do
  echo "--- $port"
  (printf '\n' | /Users/jeromequeck/CTF/toolkit/run-timeout 3 nc -v "$host" "$port") 2>&1 | head -20 || true
  /Users/jeromequeck/CTF/toolkit/run-timeout 3 curl -sS "http://$host:$port/" | head -5 || true
  echo
done
