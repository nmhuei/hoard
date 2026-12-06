#!/usr/bin/env bash
set -u

terms=(
  "6a265b9d1dedbdd4a4afb25aff74ad71"
  "sdr-challenge3.cfile"
  "sdr-challenge3"
  "Don't flip out, Thomas"
  "don-t-flip-out-thomas"
)

echo "## Spotlight filename/content search"
if command -v mdfind >/dev/null 2>&1; then
  for term in "${terms[@]}"; do
    echo "### mdfind $term"
    mdfind "$term" 2>/dev/null | sed 's/^/FOUND /' | head -50
  done
else
  echo "mdfind unavailable"
fi

echo "## Recent download-history filenames only"
history_roots=(
  "$HOME/Library/Application Support/Google/Chrome"
  "$HOME/Library/Application Support/Chromium"
  "$HOME/Library/Application Support/BraveSoftware"
  "$HOME/Library/Safari"
)

for root in "${history_roots[@]}"; do
  [ -d "$root" ] || continue
  echo "### $root"
  find "$root" -maxdepth 4 \( -name 'History' -o -name 'History.db' -o -name 'Downloads.plist' \) -print 2>/dev/null |
    while IFS= read -r db; do
      echo "DB $db"
      strings "$db" 2>/dev/null | grep -Ei '6a265b9d|sdr-challenge3|don.?t.flip|thomas|ringzer0|radionugget' | head -40 | sed 's/^/HIT /'
    done
done
