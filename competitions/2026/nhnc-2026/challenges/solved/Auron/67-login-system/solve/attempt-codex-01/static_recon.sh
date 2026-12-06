#!/bin/sh
set -eu

BIN="/work/solve/attempt-codex-01/extracted/chal/share/chal"
OUT="/work/solve/attempt-codex-01/static"
mkdir -p "$OUT"

echo "[file]"
file "$BIN"

echo "[checksec]"
if command -v checksec >/dev/null 2>&1; then
  checksec --file="$BIN" || true
fi

echo "[readelf-h]"
readelf -h "$BIN"

echo "[readelf-s interesting]"
readelf -Ws "$BIN" | grep -E 'FUNC|OBJECT|read|write|open|printf|puts|scanf|gets|system|exec|malloc|free|stack|canary|flag|seccomp' || true

echo "[strings]"
strings -a -tx "$BIN" | tee "$OUT/strings.txt"

echo "[disasm-main-candidates]"
objdump -d -Mintel "$BIN" > "$OUT/objdump.txt"
grep -nE '<(main|read|write|open|printf|puts|scanf|gets|system|exec|malloc|free)@plt|<main>|flag|login|password|admin' "$OUT/objdump.txt" "$OUT/strings.txt" || true
