#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p proton

base='https://drive.proton.me'
share_url='https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw'

curl -L --max-time 25 -A 'Mozilla/5.0 CTF research' -c proton/cookies.txt -b proton/cookies.txt \
  -o proton/share.html "$share_url"

grep -oE '/assets/static/[^"]+\.js' proton/share.html | sort -u > proton/js_paths.txt
while read -r path; do
  name="$(basename "$path")"
  curl -L --max-time 25 -A 'Mozilla/5.0 CTF research' -c proton/cookies.txt -b proton/cookies.txt \
    -o "proton/$name" "$base$path"
done < proton/js_paths.txt

echo "=== js paths ==="
cat proton/js_paths.txt

echo "=== api string grep ==="
grep -RaoE '["'\''][^"'\'']*(urls|shares|drive-api|download|children|link)[^"'\'']*["'\'']' proton/*.js | head -300 || true

echo "=== simple endpoint probes ==="
for url in \
  'https://drive-api.proton.me/urls/00MNVW0SHG' \
  'https://drive-api.proton.me/urls/00MNVW0SHG/info' \
  'https://drive-api.proton.me/urls/00MNVW0SHG/files' \
  'https://drive-api.proton.me/urls/00MNVW0SHG/children' \
  'https://drive-api.proton.me/urls/00MNVW0SHG/download' \
  'https://drive-api.proton.me/shares/00MNVW0SHG' \
; do
  safe="$(echo "$url" | tr '/:?' '___')"
  echo "--- $url"
  curl -L --max-time 20 -A 'Mozilla/5.0 CTF research' -c proton/cookies.txt -b proton/cookies.txt \
    -D "proton/${safe}.headers" -o "proton/${safe}.body" "$url" || true
  sed -n '1,30p' "proton/${safe}.headers" || true
  head -c 1000 "proton/${safe}.body" || true
  printf '\n'
done
