#!/usr/bin/env bash
set -euo pipefail

rm -rf extracted
mkdir -p extracted
for f in backups/*; do
  base=$(basename "$f")
  mkdir -p "extracted/$base"
  echo "=== TAR $base ==="
  tar -tvf "$f"
  tar -xf "$f" -C "extracted/$base"
done

echo "=== EXTRACTED TREE ==="
find extracted -maxdepth 5 -ls | sort -k11

echo "=== TEXT FILE CONTENTS ==="
find extracted -type f -maxdepth 8 -print0 | while IFS= read -r -d '' f; do
  echo "--- $f"
  file "$f"
  if file "$f" | grep -qiE 'text|empty|ASCII|UTF-8|script|OpenSSH|private key|public key'; then
    sed -n '1,200p' "$f" || true
  else
    strings -a "$f" | head -100 || true
  fi
done

echo "=== GREP PASSWORD TOKENS ==="
grep -RInaE 'architect|password|passwd|FLAG|flag|ring|zer0|matrix|neo|morpheus|trinity|oracle|cypher' extracted || true
