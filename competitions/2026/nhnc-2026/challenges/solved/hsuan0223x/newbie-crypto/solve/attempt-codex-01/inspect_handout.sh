#!/usr/bin/env bash
set -euo pipefail
cd /work
rm -rf solve/attempt-codex-01/extracted
mkdir -p solve/attempt-codex-01/extracted
echo "[zip-list]"
unzip -l handout/chal.zip
echo "[extract]"
unzip -o handout/chal.zip -d solve/attempt-codex-01/extracted
echo "[files]"
find solve/attempt-codex-01/extracted -maxdepth 3 -type f -print -exec sh -c 'echo "--- $1"; file "$1"; sed -n "1,220p" "$1" 2>/dev/null || true' sh {} \;
