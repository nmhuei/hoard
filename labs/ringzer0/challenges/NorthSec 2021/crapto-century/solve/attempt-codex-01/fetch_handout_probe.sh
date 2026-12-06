#!/usr/bin/env bash
set -euo pipefail

mkdir -p handout_probe
base="https://ringzer0ctf.com"
hash="24148bcc6a5c560c8fa24daf42c9902b"

urls=(
  "$base/files/$hash.zip"
  "$base/challenges/files/$hash.zip"
  "$base/challenges/354/$hash.zip"
  "$base/challenges/354/download"
  "$base/challenges/354/file"
)

for url in "${urls[@]}"; do
  out="handout_probe/$(printf '%s' "$url" | sed 's#[^A-Za-z0-9._-]#_#g')"
  code="$(curl -L -sS -o "$out" -w '%{http_code}' "$url" || true)"
  ctype="$(file -b "$out" 2>/dev/null || true)"
  size="$(wc -c < "$out" 2>/dev/null || echo 0)"
  echo "$code $size $ctype $url"
done
