#!/usr/bin/env bash
set -euo pipefail

cd /work
img="solve/attempt-codex-01/triage/extracted/d4c7104f4628d5d1248b82caf3546deb.jpg"
out="solve/attempt-codex-01/jpeg_checks"
rm -rf "$out"
mkdir -p "$out"

{
  echo "== identify verbose selected =="
  identify -verbose "$img" 2>/dev/null | sed -n '1,180p' || true
  echo
  echo "== jpeg markers =="
  exiv2 -pS "$img" 2>/dev/null || true
  echo
  echo "== jhead =="
  jhead -v "$img" 2>/dev/null || true
  echo
  echo "== steg tools availability =="
  for t in steghide stegseek outguess jsteg jpegtran convert python3 tesseract; do
    command -v "$t" || true
  done
  echo
  echo "== steghide empty password =="
  steghide extract -sf "$img" -p '' -xf "$out/steghide_empty.out" -f 2>&1 || true
  file "$out/steghide_empty.out" 2>/dev/null || true
  strings -a "$out/steghide_empty.out" 2>/dev/null | head -50 || true
  echo
  echo "== outguess empty password =="
  outguess -k '' -r "$img" "$out/outguess_empty.out" 2>&1 || true
  file "$out/outguess_empty.out" 2>/dev/null || true
  strings -a "$out/outguess_empty.out" 2>/dev/null | head -50 || true
  echo
  echo "== OCR rough =="
  tesseract "$img" stdout 2>/dev/null | head -120 || true
} | tee "$out/jpeg_checks.txt"
