#!/usr/bin/env bash
set -euo pipefail

cd /work
BIN=solve/attempt-codex-01/extracted/polys

echo '== relocations =='
readelf -Wr "$BIN"
echo

echo '== dynamic tags =='
readelf -Wd "$BIN"
echo

echo '== writable/load sections =='
readelf -WS "$BIN" | awk '$0 ~ /WA/ || $0 ~ /WAX/ || $2 ~ /\\.init_array|\\.fini_array|\\.got|\\.data|\\.bss/'
echo

echo '== imported calls =='
objdump -d -M intel "$BIN" | grep -E 'call.*<(_init|.*@plt|.*malloc|.*read|.*printf|.*scanf|.*memcpy|.*puts)' || true
