#!/usr/bin/env bash
set -euo pipefail

cd /work
attempt="solve/attempt-codex-01"
mkdir -p "$attempt/extract"

zipfile="handout/65d1703b26f89eabdd3f673bc2215777.zip"
echo "[+] zip sha256"
sha256sum "$zipfile"
echo "[+] zip listing"
unzip -l "$zipfile"
echo "[+] extracting"
rm -rf "$attempt/extract"
mkdir -p "$attempt/extract"
unzip -o "$zipfile" -d "$attempt/extract"
echo "[+] extracted files"
find "$attempt/extract" -maxdepth 3 -type f -print -exec file {} \;
echo "[+] strings candidates"
find "$attempt/extract" -type f -maxdepth 3 -print0 | while IFS= read -r -d '' f; do
  echo "--- $f"
  strings -a "$f" | grep -E 'FLAG-|flag|password|Ring|NSEC|heap|malloc|free' || true
done
