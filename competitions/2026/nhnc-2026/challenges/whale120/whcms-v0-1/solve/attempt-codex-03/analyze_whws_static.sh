#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-03"
BIN="$ATTEMPT/work/dist-extract/dist/bin/whws"
OUT="$ATTEMPT/whws_static"

rm -rf "$OUT"
mkdir -p "$OUT"

file "$BIN" > "$OUT/file.txt"
strings -a "$BIN" > "$OUT/strings.txt"
nm -C "$BIN" > "$OUT/nm.txt" 2>&1 || true
dwarfdump --debug-info "$BIN" > "$OUT/dwarfdump-info.txt" 2>&1 || true
dwarfdump --debug-line "$BIN" > "$OUT/dwarfdump-line.txt" 2>&1 || true

rabin2 -I "$BIN" > "$OUT/rabin-info.txt" 2>&1 || true
rabin2 -zz "$BIN" > "$OUT/rabin-strings.txt" 2>&1 || true
rabin2 -i "$BIN" > "$OUT/rabin-imports.txt" 2>&1 || true

r2 -e bin.cache=true -e scr.color=false -Aqc 'iI;izz;afl;aflj;pdf @ main;aaaa;afl' "$BIN" > "$OUT/r2-analysis.txt" 2>&1 || true

python3 "$ATTEMPT/summarize_whws_static.py" | tee "$OUT/summary.out"
