#!/bin/sh
set -eu

ATTEMPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
CHAL_DIR="$(CDPATH= cd -- "$ATTEMPT_DIR/../.." && pwd)"
OUT_DIR="$ATTEMPT_DIR/extracted"

rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR"

echo "[zip-list]"
unzip -l "$CHAL_DIR/handout/chal.zip"

echo "[extract]"
unzip -q "$CHAL_DIR/handout/chal.zip" -d "$OUT_DIR"

echo "[files]"
find "$OUT_DIR" -maxdepth 4 -type f | sort

echo "[interesting-strings]"
grep -RInE 'flag|password|admin|login|token|secret|session|jwt|sqlite|sql|eval|pickle|deserialize|subprocess|os\\.|exec' "$OUT_DIR" 2>/dev/null || true
