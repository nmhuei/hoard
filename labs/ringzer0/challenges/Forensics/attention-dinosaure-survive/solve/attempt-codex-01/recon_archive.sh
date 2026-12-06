#!/usr/bin/env bash
set -euo pipefail

root="/work"
zip="$root/handout/c7afb12d982f3683cc3b27233869157d.zip"
out="$root/solve/attempt-codex-01/work"
mkdir -p "$out"

echo "== zip sha/md5/file =="
md5sum "$zip"
sha256sum "$zip"
file "$zip"

echo "== zip listing =="
zipinfo -v "$zip" | sed -n '1,220p'

echo "== unzip test =="
unzip -t "$zip" || true

echo "== extract =="
rm -rf "$out/extract"
mkdir -p "$out/extract"
unzip -o "$zip" -d "$out/extract"

echo "== extracted files =="
find "$out/extract" -maxdepth 4 -type f -print0 |
  while IFS= read -r -d '' f; do
    rel="${f#$out/extract/}"
    echo "-- $rel"
    ls -l "$f"
    file "$f"
    md5sum "$f"
    sha256sum "$f"
    strings -a -n 4 "$f" | head -80 || true
  done

echo "== recursive binwalk if available =="
if command -v binwalk >/dev/null 2>&1; then
  find "$out/extract" -type f -print0 |
    while IFS= read -r -d '' f; do
      echo "-- binwalk ${f#$out/extract/}"
      binwalk "$f" || true
    done
else
  echo "binwalk missing"
fi
