#!/usr/bin/env bash
set -euo pipefail
bin="${1:-chal_rpc}"
echo "== file =="
file "$bin"
echo "== checksec =="
checksec --file="$bin" 2>/dev/null || true
echo "== strings =="
strings -a "$bin" | sed -n '1,240p'
echo "== symbols =="
nm -an "$bin" 2>/dev/null | sed -n '1,240p'
echo "== relocs/imports =="
objdump -T "$bin" 2>/dev/null | sed -n '1,240p'
echo "== disasm funcs =="
objdump -d -M intel "$bin" 2>/dev/null | sed -n '1,420p'
