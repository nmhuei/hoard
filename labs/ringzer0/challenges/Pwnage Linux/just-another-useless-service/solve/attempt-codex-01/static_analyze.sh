#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
BIN=./chal_sploit02.remote

{
  echo "=== file ==="
  file "$BIN"
  echo "=== sha256 ==="
  sha256sum "$BIN"
  echo "=== checksec ==="
  if command -v checksec >/dev/null 2>&1; then checksec --file="$BIN" || true; fi
  echo "=== readelf headers ==="
  readelf -hW "$BIN"
  echo "=== readelf symbols ==="
  readelf -sW "$BIN" | sed -n '1,220p'
  echo "=== readelf relocs ==="
  readelf -rW "$BIN"
  echo "=== strings ==="
  strings -a "$BIN"
  echo "=== objdump plt/main-ish ==="
  objdump -d -Mintel "$BIN" | sed -n '1,260p'
} > static_analyze.out 2>&1

cat static_analyze.out
