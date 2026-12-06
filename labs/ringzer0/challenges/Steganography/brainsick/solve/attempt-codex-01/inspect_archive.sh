#!/usr/bin/env bash
set -euo pipefail

ZIP="handout/fbeaf2dcc012234eca5aa389cf0edf89.zip"
OUT="solve/attempt-codex-01/work"
rm -rf "$OUT"
mkdir -p "$OUT/extract"

echo "[*] archive file"
file "$ZIP"
sha256sum "$ZIP"

echo "[*] archive listing"
unzip -l "$ZIP"

echo "[*] zip metadata"
zipinfo -v "$ZIP" | sed -n '1,240p'

echo "[*] extracting"
unzip -o "$ZIP" -d "$OUT/extract"

echo "[*] extracted tree"
find "$OUT/extract" -maxdepth 3 -type f -printf '%p\t%s bytes\n' | sort

echo "[*] file signatures"
find "$OUT/extract" -type f -print0 | while IFS= read -r -d '' f; do
  echo "--- $f"
  file "$f"
  sha256sum "$f"
  xxd -l 128 "$f" || true
done
