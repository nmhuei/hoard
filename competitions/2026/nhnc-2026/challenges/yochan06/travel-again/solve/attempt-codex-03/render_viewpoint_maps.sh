#!/bin/sh
set -eu

BASE="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
OUT="$BASE/map_render"
mkdir -p "$OUT"

for pdf in "$BASE"/web_evidence/viewpoint_map_front_pdf.pdf "$BASE"/web_evidence/viewpoint_map_inside_pdf.pdf; do
  name="$(basename "$pdf" .pdf)"
  echo "== $name =="
  if command -v pdftotext >/dev/null 2>&1; then
    pdftotext "$pdf" "$OUT/$name.txt" || true
    sed -n '1,220p' "$OUT/$name.txt" || true
  else
    echo "pdftotext unavailable"
  fi
  if command -v pdftoppm >/dev/null 2>&1; then
    pdftoppm -jpeg -r 160 "$pdf" "$OUT/$name" >/dev/null 2>&1 || true
    ls "$OUT"/"$name"-*.jpg 2>/dev/null || true
  else
    echo "pdftoppm unavailable"
  fi
done
