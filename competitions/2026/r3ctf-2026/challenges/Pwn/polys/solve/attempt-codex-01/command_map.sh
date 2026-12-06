#!/usr/bin/env bash
set -euo pipefail

cd /work
LD=solve/attempt-codex-01/extracted/ld-linux-x86-64.so.2
DIR=solve/attempt-codex-01/extracted
BIN=solve/attempt-codex-01/extracted/polys

echo '== jump table =='
objdump -s -j .rodata "$BIN"
echo

run_case() {
  local name=$1
  local data=$2
  echo "== $name =="
  printf '%b' "$data" | "$LD" --library-path "$DIR" "$BIN" | xxd -g1
}

run_case 'cmd0 only' '0\n'
run_case 'cmd1 only' '1\n'
run_case 'cmd2 only' '2\n'
run_case 'cmd3 only' '3\n'
run_case 'cmd4 only' '4\n'
run_case 'cmd5 only' '5\n'
run_case 'read idx0 deg0 coeff7 then show0' '0\n0\n0\n7\n3\n0\n'
