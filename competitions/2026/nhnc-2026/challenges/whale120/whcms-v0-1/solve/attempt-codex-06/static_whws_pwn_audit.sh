#!/usr/bin/env bash
set -euo pipefail

cd /work
ATT="solve/attempt-codex-06"
BIN="$ATT/whws_inner.elf"
OUT="$ATT/static"
mkdir -p "$OUT"

{
  echo "== file =="
  file "$BIN"
  echo
  echo "== sha256 =="
  sha256sum "$BIN"
  echo
  echo "== checksec =="
  if command -v checksec >/dev/null 2>&1; then
    checksec --file="$BIN" || true
  else
    echo "checksec missing"
  fi
  echo
  echo "== readelf header =="
  readelf -h "$BIN"
  echo
  echo "== readelf program headers =="
  readelf -W -l "$BIN"
  echo
  echo "== imports =="
  if command -v rabin2 >/dev/null 2>&1; then
    rabin2 -i "$BIN" || true
  else
    readelf -Ws "$BIN" | sed -n '/UND/p'
  fi
  echo
  echo "== sections =="
  readelf -W -S "$BIN"
} > "$OUT/binary_overview.txt" 2>&1

strings -a -tx "$BIN" > "$OUT/strings_tx.txt"
objdump -d -Mintel "$BIN" > "$OUT/objdump_d_intel.txt"
objdump -D -Mintel "$BIN" > "$OUT/objdump_D_intel.txt"
readelf -r "$BIN" > "$OUT/relocations.txt" 2>&1 || true

if command -v r2 >/dev/null 2>&1; then
  r2 -2 -A -q \
    -c 'e scr.color=false' \
    -c 'iI' \
    -c 'ii' \
    -c 'iz' \
    -c 'afl' \
    -c 'axt @ str.auth' \
    -c 'axt @ str.process' \
    -c 'axt @ str.whale' \
    -c 'axt @ str.admin' \
    -c 'pdf @ main' \
    -c 'q' "$BIN" > "$OUT/r2_overview.txt" 2>&1 || true
  r2 -2 -A -q \
    -c 'e scr.color=false' \
    -c 's 0x4150' \
    -c 'pdr 1800' \
    -c 'q' "$BIN" > "$OUT/r2_handler_pdr_0x4150.txt" 2>&1 || true
fi

python3 "$ATT/analyze_static_whws.py"
