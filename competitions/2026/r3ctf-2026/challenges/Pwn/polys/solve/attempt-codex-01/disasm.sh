#!/usr/bin/env bash
set -euo pipefail

cd /work
BIN=solve/attempt-codex-01/extracted/polys

for sym in main init read_bytes read_uint32 scan_uint32 read_poly add_polys multiply_polys show_poly ntt mod_pow; do
  echo "===== $sym ====="
  objdump -d -M intel --disassemble="$sym" "$BIN"
  echo
done
