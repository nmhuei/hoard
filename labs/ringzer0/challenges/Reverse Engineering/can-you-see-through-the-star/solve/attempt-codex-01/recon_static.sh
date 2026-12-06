#!/usr/bin/env bash
set -euo pipefail

cd /work
mkdir -p solve/attempt-codex-01/extract
rm -rf solve/attempt-codex-01/extract/*

echo "[zip-list]"
unzip -l handout/119bf9c54bbac262a37b90cc24d2bedc.zip

echo "[extract]"
unzip -o handout/119bf9c54bbac262a37b90cc24d2bedc.zip -d solve/attempt-codex-01/extract

echo "[files]"
find solve/attempt-codex-01/extract -maxdepth 3 -type f -print0 |
  xargs -0 -r file

echo "[hashes]"
find solve/attempt-codex-01/extract -maxdepth 3 -type f -print0 |
  xargs -0 -r sha256sum

echo "[strings]"
find solve/attempt-codex-01/extract -maxdepth 3 -type f -print0 |
  while IFS= read -r -d '' f; do
    echo "===== $f ====="
    strings -a "$f" | sed -n '1,220p'
  done
