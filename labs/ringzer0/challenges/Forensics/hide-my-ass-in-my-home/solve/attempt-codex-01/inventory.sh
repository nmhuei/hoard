#!/usr/bin/env bash
set -euo pipefail

cd /work
echo "[nonce] ${NONCE:-none}"
echo "[zip]"
ls -l handout
sha256sum handout/68789bfba0a2a675cab56db26e5d5bba.zip
unzip -l handout/68789bfba0a2a675cab56db26e5d5bba.zip

rm -rf solve/attempt-codex-01/work
mkdir -p solve/attempt-codex-01/work
unzip -o handout/68789bfba0a2a675cab56db26e5d5bba.zip -d solve/attempt-codex-01/work

echo "[tree]"
find solve/attempt-codex-01/work -maxdepth 3 -type f -print0 | sort -z | xargs -0 -I{} sh -c 'printf "%s\n" "$1"; file "$1"; ls -l "$1"; sha256sum "$1"' sh {}

echo "[strings-flag]"
find solve/attempt-codex-01/work -type f -maxdepth 3 -print0 | while IFS= read -r -d '' f; do
  echo "## $f"
  strings -a "$f" | grep -Eia 'FLAG-|flag|ring|zero|ctf|password|secret|key|home|ass' || true
done
