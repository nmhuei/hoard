#!/usr/bin/env sh
set -eu

if [ "$#" -lt 1 ]; then
  echo "usage: $0 http://<fresh-instance>.chal3.teagod.tech:8001/ [nonce]" >&2
  exit 2
fi

BASE="$1"
NONCE="${2:-CDX05_FLOAT_OPERATOR}"
CHALLENGE_DIR="$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)"

exec /Users/jeromequeck/CTF/toolkit/run-timeout 300 \
  /Users/jeromequeck/CTF/sandbox/box "$CHALLENGE_DIR" \
  python3 solve/attempt-codex-05/float_affordability_probe.py \
    --base "$BASE" \
    --nonce "$NONCE" \
    --wait 3 \
    --replays 4 \
    --event-cycles 8 \
    --greedy-steps 80
