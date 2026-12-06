#!/usr/bin/env bash
set -euo pipefail

ATTEMPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CHAL_DIR="$(cd "$ATTEMPT_DIR/../.." && pwd)"
OUT="$ATTEMPT_DIR/workcopy"

rm -rf "$OUT"
mkdir -p "$OUT"
unzip -q "$CHAL_DIR/handout/dist.zip" -d "$OUT/dist"
find "$OUT/dist" -maxdepth 3 -type f -print | sort > "$ATTEMPT_DIR/workcopy_files.txt"
sha256sum "$OUT/dist/static/"* > "$ATTEMPT_DIR/static_sha256.txt"
file "$OUT/dist/static/"* > "$ATTEMPT_DIR/static_file.txt"
