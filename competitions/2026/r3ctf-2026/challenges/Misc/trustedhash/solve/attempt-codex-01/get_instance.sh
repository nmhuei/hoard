#!/usr/bin/env bash
set -euo pipefail
cd /Users/jeromequeck/CTF
set -a
source competitions/r3ctf-2026/.env
set +a
base=https://ctf2026.r3kapig.com
# Start or renew our challenge instance; ignore if already running.
curl -fsS -X POST -H "Authorization: Bearer ${R3CTF_TOKEN}" "$base/api/game/1/challenge/17/instance" >/tmp/trustedhash_start.json || true
curl -fsS -H "Authorization: Bearer ${R3CTF_TOKEN}" "$base/api/game/1/instance" \
  | python3 -c 'import sys,json; data=json.load(sys.stdin); print(json.dumps(data, indent=2))'
