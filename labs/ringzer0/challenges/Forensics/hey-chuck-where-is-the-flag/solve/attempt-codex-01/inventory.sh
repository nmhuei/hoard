#!/usr/bin/env bash
set -euo pipefail

zip_path="../../handout/a26a10853f9d170feba6ab9b627ad156.zip"
work="work/inventory"
rm -rf "$work"
mkdir -p "$work/extract"

{
  echo "== zip listing =="
  unzip -l "$zip_path"
  echo
  echo "== zip comments/test =="
  unzip -z "$zip_path" || true
  unzip -t "$zip_path"
} > "$work/archive.txt" 2>&1

unzip -qq "$zip_path" -d "$work/extract"

{
  echo "== extracted files =="
  find "$work/extract" -maxdepth 3 -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    printf "\n-- %s --\n" "$f"
    file "$f"
    stat -c 'size=%s mtime=%y' "$f" 2>/dev/null || stat -f 'size=%z mtime=%Sm' "$f"
  done
  echo
  echo "== printable strings with flag/chuck hints =="
  find "$work/extract" -type f -print0 | while IFS= read -r -d '' f; do
    strings -a -n 4 "$f" | grep -Eai 'FLAG-|flag|chuck|ring|zer0|ctf|password|key|secret' && echo "[source] $f" || true
  done
} > "$work/files.txt" 2>&1

find "$work/extract" -type f -print > "$work/filelist.txt"
cat "$work/archive.txt"
cat "$work/files.txt"
