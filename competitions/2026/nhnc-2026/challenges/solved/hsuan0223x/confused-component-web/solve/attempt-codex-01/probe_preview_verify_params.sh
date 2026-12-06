#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:34148}"
out_dir="$(cd "$(dirname "$0")" && pwd)/preview_verify_params"
mkdir -p "$out_dir"

queries=(
  "/preview?file=/assets/manual.css;name=auth;handler=component;payload=test;proof=test"
  "/preview?file=/assets/manual.css;name=auth;handler=component;payload=admin;proof=admin"
  "/preview?file=/assets/manual.css;name=auth;handler=component;payload=admin;proof=00000000000000000000000000000000"
  "/preview?file=/assets/manual.css;name=auth;handler=component;payload=NHNC%7Btest%7D;proof=00000000000000000000000000000000"
  "/preview?file=/assets/manual.css;name=auth;handler=component;input=admin;proof=admin"
  "/preview?file=/assets/manual.css;name=auth;handler=component;data=admin;proof=admin"
  "/preview?file=/assets/manual.css;name=auth;handler=component;payload=admin;token=admin"
  "/preview?file=/assets/manual.css;name=auth;handler=component;payload=admin;signature=admin"
)

{
  printf 'base=%s\n' "$base"
  i=0
  for q in "${queries[@]}"; do
    i=$((i + 1))
    body="$out_dir/$(printf '%02d' "$i").body"
    headers="$out_dir/$(printf '%02d' "$i").headers"
    : > "$body"; : > "$headers"
    code="$(curl -sS -m 10 -D "$headers" -o "$body" -w '%{http_code}' "$base$q" || true)"
    printf '\n%s code=%s bytes=%s\n' "$q" "$code" "$(wc -c < "$body" | tr -d ' ')"
    awk 'BEGIN{IGNORECASE=1}/^(HTTP|Set-Cookie|Location|Content-Type|Content-Length)/{print}' "$headers"
    LC_ALL=C tr '\n' ' ' < "$body" | head -c 1200
    printf '\n'
  done
} | tee "$out_dir/summary.txt"
