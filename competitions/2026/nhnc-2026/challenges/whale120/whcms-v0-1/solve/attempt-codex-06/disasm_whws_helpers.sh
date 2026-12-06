#!/usr/bin/env bash
set -euo pipefail

cd /work
ATT="solve/attempt-codex-06"
BIN="$ATT/whws_inner.elf"
OUT="$ATT/static/helpers"
mkdir -p "$OUT"

if ! command -v r2 >/dev/null 2>&1; then
  echo "r2 missing" > "$OUT/error.txt"
  exit 0
fi

for addr in 0x2ff0 0x30d0 0x34b0 0x3600 0x3710 0x3b80 0x3c80 0x3e00 0x3ee0 0x3ff0; do
  r2 -2 -A -q \
    -c 'e scr.color=false' \
    -c "s $addr" \
    -c 'pdf' \
    -c 'q' "$BIN" > "$OUT/$addr.txt" 2>&1 || true
done

python3 "$ATT/summarize_whws_helpers.py"
