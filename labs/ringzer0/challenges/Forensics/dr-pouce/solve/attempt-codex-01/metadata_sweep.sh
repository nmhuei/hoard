#!/usr/bin/env bash
set -euo pipefail
cd /work/solve/attempt-codex-01/extract

echo "## file"
file DR_Pouce.jpg DR_Pouce.pdf

echo "## exiftool"
if command -v exiftool >/dev/null; then
  exiftool -a -u -g1 DR_Pouce.jpg DR_Pouce.pdf
else
  echo "exiftool missing"
fi

echo "## pdfinfo"
if command -v pdfinfo >/dev/null; then
  pdfinfo -meta DR_Pouce.pdf || pdfinfo DR_Pouce.pdf || true
else
  echo "pdfinfo missing"
fi

echo "## pdf text"
if command -v pdftotext >/dev/null; then
  pdftotext -layout DR_Pouce.pdf -
else
  echo "pdftotext missing"
fi

echo "## interesting strings"
strings -a -n 5 DR_Pouce.jpg | head -200
echo "---- pdf strings ----"
strings -a -n 5 DR_Pouce.pdf | head -200
