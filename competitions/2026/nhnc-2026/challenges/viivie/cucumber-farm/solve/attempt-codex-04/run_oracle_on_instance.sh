#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "usage: $0 http://<fresh-instance>.chal3.teagod.tech:8001/ [extra live_logic_bypass_oracle.py args...]" >&2
  exit 2
fi

BASE="$1"
shift

ATTEMPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CHALLENGE_DIR="$(cd "$ATTEMPT_DIR/../.." && pwd)"
CTF_ROOT="${CTF_ROOT:-/Users/jeromequeck/CTF}"

exec "$CTF_ROOT/toolkit/run-timeout" "${ORACLE_TIMEOUT_SECS:-900}" \
  "$CTF_ROOT/sandbox/box" "$CHALLENGE_DIR" \
  python3 solve/attempt-codex-04/live_logic_bypass_oracle.py \
  --base "$BASE" --timeout "${HTTP_TIMEOUT_SECS:-12}" "$@"
