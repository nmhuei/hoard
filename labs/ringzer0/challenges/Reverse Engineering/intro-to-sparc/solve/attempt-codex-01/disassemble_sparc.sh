#!/bin/sh
set -eu

cd /work
bin=solve/attempt-codex-01/extracted/IntroToSparc
out=solve/attempt-codex-01/disassembly.txt

{
  echo "== symbols =="
  readelf -sW "$bin"
  echo
  echo "== relocations =="
  readelf -rW "$bin"
  echo
  echo "== sections =="
  readelf -SW "$bin"
  echo
  echo "== full disassembly =="
  objdump -d -Mintel "$bin" 2>/dev/null || objdump -d "$bin"
  echo
  echo "== rodata dump =="
  objdump -s -j .rodata "$bin"
} | tee "$out"
