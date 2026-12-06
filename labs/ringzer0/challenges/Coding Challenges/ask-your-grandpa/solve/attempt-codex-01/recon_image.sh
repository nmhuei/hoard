#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
attempt="solve/attempt-codex-01"
rm -rf "$attempt/extracted"
mkdir -p "$attempt/extracted"
unzip -o handout/8c80cb5cc7b85aee2ecc5c613af111c8.zip -d "$attempt/extracted" >/dev/null

img="$attempt/extracted/2033bb1b194adace86f99c7bb7d72e81.jpg"
{
  echo "== file =="
  file "$img"
  echo
  echo "== hashes =="
  md5sum "$img"
  sha256sum "$img"
  echo
  echo "== strings FLAG-ish =="
  strings -a "$img" | grep -aEi 'flag|FLAG-|ring|ctf|password|comment|exif|jfif' || true
  echo
  echo "== exiftool =="
  exiftool "$img" 2>/dev/null || true
  echo
  echo "== binwalk =="
  binwalk "$img" 2>/dev/null || true
} | tee "$attempt/recon_image.log"
