#!/usr/bin/env bash
set -euo pipefail
cd /work
ATTEMPT='competitions/ringzer0/challenges/Pwnage Linux/remote-auth/solve/attempt-codex-01'
ZIP='competitions/ringzer0/challenges/Reverse Engineering/the-supreme-bash/handout/d113d7e161ffbcbe93740c86cb611d66.zip'
mkdir -p "$ATTEMPT/raobash"
unzip -o "$ZIP" -d "$ATTEMPT/raobash"
file "$ATTEMPT/raobash/"*
sha256sum "$ATTEMPT/raobash/"*
strings -a "$ATTEMPT/raobash/raobash" | tee "$ATTEMPT/raobash_strings.out"
echo "== checksec/file headers =="
readelf -h "$ATTEMPT/raobash/raobash"
echo "== imported funcs =="
objdump -T "$ATTEMPT/raobash/raobash" | sed -n '1,160p'
echo "== disasm main-ish symbols =="
nm -an "$ATTEMPT/raobash/raobash" 2>/dev/null | sed -n '1,200p' || true
