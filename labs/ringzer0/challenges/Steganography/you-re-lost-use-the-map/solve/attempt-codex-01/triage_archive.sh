#!/usr/bin/env bash
set -euo pipefail

cd /work
out="solve/attempt-codex-01/triage"
rm -rf "$out"
mkdir -p "$out/extracted"

zipfile="handout/a892385285c917f18f0f942457b90c0a.zip"
{
  echo "== zipinfo =="
  zipinfo "$zipfile" || true
  echo
  echo "== unzip =="
} > "$out/triage.txt"

unzip -o "$zipfile" -d "$out/extracted" >> "$out/triage.txt" 2>&1

{
  echo
  echo "== files =="
  find "$out/extracted" -maxdepth 3 -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    printf '%s\n' "--- $f"
    file "$f"
    stat -c 'size=%s bytes' "$f" 2>/dev/null || stat -f 'size=%z bytes' "$f"
    sha256sum "$f" 2>/dev/null || shasum -a 256 "$f"
  done
  echo
  echo "== strings FLAG/url/gps-ish =="
  find "$out/extracted" -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    echo "--- $f"
    strings -a -n 4 "$f" | grep -Eai 'FLAG-|flag|ringzer0|gps|lat|lon|map|coord|http|key|password|steg|exif' || true
  done
  echo
  echo "== exiftool =="
  find "$out/extracted" -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    echo "--- $f"
    exiftool "$f" 2>/dev/null || true
  done
  echo
  echo "== binwalk =="
  find "$out/extracted" -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    echo "--- $f"
    binwalk "$f" 2>/dev/null || true
  done
} >> "$out/triage.txt" 2>&1

cat "$out/triage.txt"
