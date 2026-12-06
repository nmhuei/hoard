#!/usr/bin/env bash
set -euo pipefail

cd /work
mkdir -p solve/attempt-codex-01/work
cd solve/attempt-codex-01/work
rm -rf extracted
mkdir extracted

echo "[nonce] ${NONCE:-none}"
echo "[zipinfo]"
zipinfo ../../../handout/5f848a2b5b8d1c9fa130866c8bd15307.zip || true
echo "[unzip]"
unzip -o ../../../handout/5f848a2b5b8d1c9fa130866c8bd15307.zip -d extracted
echo "[tree]"
find extracted -maxdepth 3 -type f -print -exec file {} \;
echo "[hashes]"
find extracted -type f -maxdepth 3 -print0 | xargs -0 sha256sum
echo "[strings]"
for f in extracted/*; do
  echo "----- $f"
  strings -a "$f" | head -200
done
