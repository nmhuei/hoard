#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"
chmod +x vault.bin

rm -rf local-model
mkdir local-model
cd local-model

for mode in no-nul nul newline newline-nul; do
  rm -f password.conf flag.txt
  case "$mode" in
    no-nul) printf 'codex-vault-pass' > password.conf; input='codex-vault-pass' ;;
    nul) printf 'codex-vault-pass\000' > password.conf; input='codex-vault-pass' ;;
    newline) printf 'codex-vault-pass\n' > password.conf; input='codex-vault-pass\n' ;;
    newline-nul) printf 'codex-vault-pass\n\000' > password.conf; input='codex-vault-pass\n' ;;
  esac
  printf 'LOCALFLAG\n' > flag.txt
  printf '%s\n' "=== $mode ==="
  printf "$input" | ../vault.bin || true
done
