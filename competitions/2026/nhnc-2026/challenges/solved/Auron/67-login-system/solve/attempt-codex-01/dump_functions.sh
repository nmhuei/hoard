#!/bin/sh
set -eu
BIN="/work/solve/attempt-codex-01/extracted/chal/share/chal"
OUT="/work/solve/attempt-codex-01/deep/functions.txt"
mkdir -p "$(dirname "$OUT")"
if command -v r2 >/dev/null 2>&1; then
  r2 -2 -A -q \
    -c 'e scr.color=false' \
    -c 'pdf @ 0x1229' \
    -c 'pdf @ 0x1283' \
    -c 'pdf @ 0x12e5' \
    -c 'pdf @ 0x1343' \
    -c 'pdf @ 0x141f' \
    -c 'pdf @ 0x14d1' \
    -c 'pdf @ 0x154e' \
    -c 'pdf @ 0x15ba' \
    -c 'pdf @ 0x1641' \
    "$BIN" | tee "$OUT"
else
  echo "no r2"
fi
