#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:9000}"
attempt_dir="$(cd "$(dirname "$0")" && pwd)"
token_file="/Users/jeromequeck/CTF/competitions/nhnc-2026/.token"
out_dir="$attempt_dir/instance"
mkdir -p "$out_dir"

if [[ ! -s "$token_file" ]]; then
  echo "missing token file" >&2
  exit 2
fi

token="$(tr -d '\r\n' < "$token_file")"
body="$out_dir/create.body.txt"
headers="$out_dir/create.headers.txt"
jar="$out_dir/cookies.txt"
code="$(curl -sS -m 30 -D "$headers" -o "$body" -w '%{http_code}' -c "$jar" \
  -X POST "$base/create" \
  --data-urlencode "token=$token" \
  --data-urlencode "captcha=" || true)"

printf 'create_code=%s\n' "$code" | tee "$out_dir/summary.txt"
printf 'body_bytes=%s\n' "$(wc -c < "$body" | tr -d ' ')" | tee -a "$out_dir/summary.txt"
if rg -qi '^Location:' "$headers"; then
  location="$(awk 'BEGIN{IGNORECASE=1}/^Location:/{print $2}' "$headers" | tr -d '\r' | tail -1)"
  redirected="$out_dir/redirected.body.txt"
  redirected_headers="$out_dir/redirected.headers.txt"
  redirect_code="$(curl -sS -m 30 -D "$redirected_headers" -o "$redirected" -w '%{http_code}' -b "$jar" "$base$location" || true)"
  printf 'redirect_location=%s\nredirect_code=%s\nredirect_body_bytes=%s\n' "$location" "$redirect_code" "$(wc -c < "$redirected" | tr -d ' ')" | tee -a "$out_dir/summary.txt"
fi
rg -o 'https?://[^"'\'' <)]+' "$out_dir"/*.body.txt | sed 's/^[^:]*://; s/[),.]*$//' | sort -u > "$out_dir/urls.txt" || true
if [[ -s "$out_dir/urls.txt" ]]; then
  printf 'urls:\n' | tee -a "$out_dir/summary.txt"
  sed 's/^/  /' "$out_dir/urls.txt" | tee -a "$out_dir/summary.txt"
fi
printf '\nbody preview:\n' | tee -a "$out_dir/summary.txt"
sed -n '1,120p' "$body" | tee -a "$out_dir/summary.txt"
