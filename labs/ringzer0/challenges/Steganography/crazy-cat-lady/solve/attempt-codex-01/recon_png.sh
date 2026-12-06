#!/usr/bin/env bash
set -euo pipefail

img="handout/6981cdaa2a3e327811985683a596c916.png"
out="solve/attempt-codex-01/recon"
mkdir -p "$out"

{
  echo "== file =="
  file "$img"
  echo
  echo "== sha256/size =="
  sha256sum "$img"
  wc -c "$img"
  echo
  echo "== pngcheck =="
  pngcheck -v "$img" || true
  echo
  echo "== exiftool =="
  if command -v exiftool >/dev/null 2>&1; then exiftool "$img"; else echo "exiftool missing"; fi
  echo
  echo "== strings flag-ish =="
  strings -a -n 4 "$img" | tee "$out/strings.txt" | grep -Ei 'flag|FLAG|RING|zer0|ctf|key|pass|cat|meow|\\{|\\}' || true
  echo
  echo "== binwalk =="
  if command -v binwalk >/dev/null 2>&1; then binwalk "$img"; else echo "binwalk missing"; fi
  echo
  echo "== zsteg quick =="
  if command -v zsteg >/dev/null 2>&1; then zsteg "$img"; else echo "zsteg missing"; fi
} | tee "$out/recon.log"
