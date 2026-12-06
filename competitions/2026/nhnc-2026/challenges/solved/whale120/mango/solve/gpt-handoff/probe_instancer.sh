#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
base="${1:-https://nhnc-whale.whale-tw.com/}"
out="instancer"
mkdir -p "$out"

echo "== root headers/body =="
curl -skS --max-time 15 -D "$out/root.headers" "$base" -o "$out/root.html"
sed -n '1,80p' "$out/root.headers"
sed -n '1,220p' "$out/root.html"

echo
echo "== asset refs =="
grep -Eo '(src|href)="[^"]+"' "$out/root.html" | sed 's/^[^"]*"//;s/"$//' | sort -u | tee "$out/assets.txt"

while IFS= read -r asset; do
  case "$asset" in
    http*) url="$asset" ;;
    /*) url="${base%/}$asset" ;;
    *) url="${base%/}/$asset" ;;
  esac
  safe="$(printf '%s' "$asset" | tr -c 'A-Za-z0-9._-' '_')"
  echo
  echo "== asset $asset =="
  curl -skS --max-time 15 -D "$out/$safe.headers" "$url" -o "$out/$safe.body" || true
  sed -n '1,40p' "$out/$safe.headers" || true
  sed -n '1,220p' "$out/$safe.body" || true
done < "$out/assets.txt"
