#!/usr/bin/env bash
set -euo pipefail

md5_name='2e76cce22d72041586086baa6ef09e66'
roots=(
  "$HOME/Downloads"
  "$HOME/Desktop"
  "$HOME/Documents"
  "$HOME/CTF"
  "$HOME/Desktop/CTF"
  "$HOME/.cache"
)

echo "== filename search =="
for root in "${roots[@]}"; do
  [ -d "$root" ] || continue
  echo "-- $root"
  find "$root" \
    \( -name "${md5_name}*" -o -iname '*sdr-challenge1*' -o -iname '*onandoff*' -o -iname '*you*turn*me*off*' \) \
    -type f -maxdepth 8 -print 2>/dev/null || true
done

echo "== small zip md5 search =="
for root in "${roots[@]}"; do
  [ -d "$root" ] || continue
  find "$root" -type f -name '*.zip' -size -100M -maxdepth 8 -print 2>/dev/null | while IFS= read -r f; do
    got=$(md5 -q "$f" 2>/dev/null || true)
    if [ "$got" = "$md5_name" ]; then
      echo "MD5MATCH $f"
    fi
  done
done
