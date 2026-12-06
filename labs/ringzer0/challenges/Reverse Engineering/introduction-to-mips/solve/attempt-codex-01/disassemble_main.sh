#!/usr/bin/env bash
set -euo pipefail

cd /work/solve/attempt-codex-01/work
bin=extracted/e141b6f7f0c839a31ee44420c4b64b5d
{
  echo "===== symbols ====="
  readelf -Ws "$bin" | egrep ' main$| printf| scanf| atoi| puts'
  echo "===== sections ====="
  readelf -S "$bin"
  echo "===== disassembly ====="
  if command -v mipsel-linux-gnu-objdump >/dev/null 2>&1; then
    mipsel-linux-gnu-objdump -d "$bin"
  elif command -v llvm-objdump >/dev/null 2>&1; then
    llvm-objdump -d "$bin"
  else
    objdump -D "$bin"
  fi
} | tee disassembly.txt
