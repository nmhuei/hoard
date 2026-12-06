#!/usr/bin/env bash
set -euo pipefail

patterns=(
  "1d3e3cfb8db99defb7be1aa1169bec2c"
  "sdr-challenge2"
  "SDR-333"
  "Scwhifty"
)

roots=(
  "$HOME/Downloads"
  "$HOME/Desktop"
  "$HOME/Documents"
  "$HOME/Library/Caches"
  "/tmp"
)

for root in "${roots[@]}"; do
  [[ -e "$root" ]] || continue
  echo "== $root =="
  for pat in "${patterns[@]}"; do
    find "$root" -maxdepth 5 -iname "*$pat*" -print 2>/dev/null | sed 's/^/FILE /' || true
  done
done
