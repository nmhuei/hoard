#!/usr/bin/env bash
set -euo pipefail

ATTEMPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMG_DIR="$ATTEMPT_DIR/workcopy/dist/static"
OUT="$ATTEMPT_DIR/tool_probe_out"
mkdir -p "$OUT"

{
  echo "## strings"
  for f in "$IMG_DIR"/background.jpg "$IMG_DIR"/logo.png; do
    echo "### $f"
    strings -a -n 6 "$f" | sed -n '1,200p'
  done

  echo "## binwalk"
  for f in "$IMG_DIR"/background.jpg "$IMG_DIR"/logo.png; do
    echo "### $f"
    binwalk "$f" || true
  done

  echo "## stegseek metadata/no-pass quick check"
  for f in "$IMG_DIR"/background.jpg "$IMG_DIR"/logo.png; do
    echo "### $f"
    stegseek --seed "$f" 2>&1 | sed -n '1,120p' || true
  done
} > "$OUT/visual_tool_probe.txt"

grep -RaiE 'grey\\{|gray\\{|NHNC\\{|flag\\{|ctf\\{' "$OUT" "$IMG_DIR" > "$OUT/flagish_grep.txt" || true
wc -c "$IMG_DIR"/background.jpg "$IMG_DIR"/logo.png > "$OUT/image_sizes.txt"
