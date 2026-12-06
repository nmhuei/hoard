#!/usr/bin/env bash
set -euo pipefail
cd /work
for url in \
  "https://ringzer0ctf.com/api/challenges/181" \
  "https://ringzer0ctf.com/api/challenge/181" \
  "https://ringzer0ctf.com/api/v1/challenges/181" \
  "https://ringzer0ctf.com/api/challenges"; do
  echo "=== $url ==="
  curl -L --max-time 10 -sS "$url" | head -c 2000
  echo
done
