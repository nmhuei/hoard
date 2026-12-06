#!/usr/bin/env bash
set -euo pipefail
cd /work
urls=(
  "https://ringzer0ctf.com/challenges/181/download"
  "https://ringzer0ctf.com/challenges/181/file"
  "https://ringzer0ctf.com/files/181"
  "https://ringzer0ctf.com/files/5925aa85f2884be6e84cda12342d4d2b"
  "https://ringzer0ctf.com/files/5925aa85f2884be6e84cda12342d4d2b.zip"
  "https://ringzer0ctf.com/download/5925aa85f2884be6e84cda12342d4d2b"
)
for url in "${urls[@]}"; do
  out="solve/attempt-codex-01/fetch-$(echo "$url" | tr -c 'A-Za-z0-9' '_')"
  echo "=== $url ==="
  curl -L --max-time 10 -sS -D "$out.headers" -o "$out.body" "$url" || true
  file "$out.body" || true
  wc -c "$out.body" || true
  head -c 120 "$out.body" | sed $'s/[^[:print:]\t]/./g' || true
  echo
done
