#!/usr/bin/env bash
set -u

patterns=(
  "6a265b9d1dedbdd4a4afb25aff74ad71*"
  "sdr-challenge3.cfile"
  "*sdr*challenge3*"
)

roots=(
  "$HOME/Downloads"
  "$HOME/Desktop"
  "$HOME/Documents"
  "/Users/jeromequeck/CTF"
  "/tmp"
)

for root in "${roots[@]}"; do
  [ -d "$root" ] || continue
  echo "## $root"
  for pat in "${patterns[@]}"; do
    find "$root" -name "$pat" -print 2>/dev/null | sed 's/^/FOUND /'
  done
done
