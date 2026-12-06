#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p image_analysis

for f in proton_files/not_hidden.png proton_files/backup01.png; do
  base="$(basename "$f")"
  echo "=== $f ==="
  file "$f"
  sha256sum "$f"
  identify -verbose "$f" > "image_analysis/${base}.identify.txt" 2>&1 || true
  exiftool "$f" > "image_analysis/${base}.exiftool.txt" 2>&1 || true
  pngcheck -v "$f" > "image_analysis/${base}.pngcheck.txt" 2>&1 || true
  strings -a -n 4 "$f" > "image_analysis/${base}.strings.txt" || true
  grep -RaniE 'NHNC|flag|kira|0x0|password|secret|note|ctf|zip|7z|rar|PK' "image_analysis/${base}."* || true
done

if command -v zsteg >/dev/null 2>&1; then
  zsteg -a proton_files/not_hidden.png > image_analysis/not_hidden.zsteg.txt 2>&1 || true
  zsteg -a proton_files/backup01.png > image_analysis/backup01.zsteg.txt 2>&1 || true
  grep -RaniE 'NHNC|flag|kira|secret|password|note|ctf' image_analysis/*.zsteg.txt || true
else
  echo "zsteg missing"
fi
