#!/usr/bin/env bash
set -euo pipefail

ATTEMPT="solve/attempt-codex-01"
ZIP="handout/866b7dce427d6bdc929dad0b886c12a2.zip"
OUT="$ATTEMPT/recon_static.out"
WORK="$ATTEMPT/unpacked"

rm -rf "$WORK"
mkdir -p "$WORK"

{
  echo "== archive =="
  unzip -l "$ZIP"
  echo
  echo "== unpack =="
  unzip -o "$ZIP" -d "$WORK"
  echo
  echo "== files =="
  find "$WORK" -maxdepth 3 -type f -print0 | while IFS= read -r -d '' f; do
    echo "-- $f"
    file "$f"
    sha256sum "$f"
  done
  echo
  echo "== strings =="
  find "$WORK" -maxdepth 3 -type f -print0 | while IFS= read -r -d '' f; do
    echo "-- strings $f"
    strings -a -tx "$f" | sed -n '1,240p'
  done
  echo
  echo "== elf metadata =="
  find "$WORK" -maxdepth 3 -type f -print0 | while IFS= read -r -d '' f; do
    if file "$f" | grep -q 'ELF'; then
      echo "-- readelf -hSsr $f"
      readelf -h "$f" || true
      readelf -S "$f" || true
      readelf -s "$f" || true
      readelf -r "$f" || true
      echo "-- objdump -drwC $f"
      objdump -drwC "$f" | sed -n '1,260p' || true
    fi
  done
} > "$OUT" 2>&1

cat "$OUT"
