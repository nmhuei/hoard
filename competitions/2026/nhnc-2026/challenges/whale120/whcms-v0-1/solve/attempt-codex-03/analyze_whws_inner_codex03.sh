#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-03"
BIN="$ATTEMPT/whws_inner/whws_inner.elf"
OUT="$ATTEMPT/whws_inner_static"

rm -rf "$OUT"
mkdir -p "$OUT"

file "$BIN" > "$OUT/file.txt"
shasum -a 256 "$BIN" > "$OUT/sha256.txt"
strings -a -t x "$BIN" > "$OUT/strings-tx.txt"
rabin2 -I "$BIN" > "$OUT/rabin-info.txt" 2>&1 || true
rabin2 -S "$BIN" > "$OUT/rabin-sections.txt" 2>&1 || true
rabin2 -zz "$BIN" > "$OUT/rabin-strings.txt" 2>&1 || true
rabin2 -i "$BIN" > "$OUT/rabin-imports.txt" 2>&1 || true
r2 -e bin.cache=true -e scr.color=false -Aqc 'iI;is;ii;izz;afl;aflj;s main;pdf;iz~auth;izz~auth;izz~process;izz~upload;izz~ffmpeg;izz~not;izz~ready;izz~whale;izz~admin;axt @@ str.*' "$BIN" > "$OUT/r2-analysis.txt" 2>&1 || true
objdump -d "$BIN" > "$OUT/objdump-d.txt" 2>&1 || true

python3 "$ATTEMPT/summarize_whws_inner_codex03.py" | tee "$OUT/summary.out"
