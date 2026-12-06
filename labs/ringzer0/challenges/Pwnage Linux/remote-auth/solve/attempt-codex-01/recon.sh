#!/usr/bin/env bash
set -euo pipefail
cd /work
mkdir -p solve/attempt-codex-01/unpacked
unzip -o handout/5925aa85f2884be6e84cda12342d4d2b.zip -d solve/attempt-codex-01/unpacked
find solve/attempt-codex-01/unpacked -maxdepth 2 -type f -print -exec file {} \; -exec sh -c 'echo "--- strings $1"; strings -a "$1" | head -200' sh {} \;
