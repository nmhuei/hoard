#!/usr/bin/env sh
set -eu

CHALLENGE_DIR="$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)"
COMP_DIR="$(CDPATH= cd -- "$CHALLENGE_DIR/../../.." && pwd)"
TOKEN_FILE="$COMP_DIR/.token"
NONCE="${1:-CDX05_FLOAT_STORED_TOKEN}"
CHALLENGE_REL="${CHALLENGE_DIR#$COMP_DIR/}"

if [ ! -s "$TOKEN_FILE" ]; then
  echo "missing token file: $TOKEN_FILE" >&2
  exit 2
fi

exec /Users/jeromequeck/CTF/toolkit/run-timeout 360 \
  /Users/jeromequeck/CTF/sandbox/box "$COMP_DIR" \
  python3 "$CHALLENGE_REL/solve/attempt-codex-05/float_affordability_probe.py" \
    --base http://chal3.teagod.tech:8001/ \
    --create-if-instancer \
    --nonce "$NONCE" \
    --wait 3 \
    --replays 4 \
    --event-cycles 10 \
    --greedy-steps 100
