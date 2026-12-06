#!/usr/bin/env bash
set -euo pipefail

base="http://chal2.teagod.tech:8003"
out_dir="$(cd "$(dirname "$0")" && pwd)/recon"
mkdir -p "$out_dir"

paths=(
  "/"
  "/robots.txt"
  "/sitemap.xml"
  "/.well-known/security.txt"
  "/favicon.ico"
  "/whois"
  "/whoami"
  "/api"
  "/api/whois"
  "/flag"
)

for path in "${paths[@]}"; do
  safe="$(printf '%s' "$path" | sed 's#/#_#g; s#[^A-Za-z0-9_.-]#_#g')"
  [ "$safe" = "_" ] && safe="root"
  curl -sS -D "$out_dir/${safe}.headers" \
    -o "$out_dir/${safe}.body" \
    --max-time 10 \
    --path-as-is \
    "$base$path" || true
done

curl -sS -L -D "$out_dir/root_follow.headers" \
  -o "$out_dir/root_follow.body" \
  --max-time 10 \
  "$base/" || true

{
  echo "### headers"
  sed -n '1,80p' "$out_dir/root.headers" 2>/dev/null || true
  echo
  echo "### root body first 200 lines"
  sed -n '1,200p' "$out_dir/root.body" 2>/dev/null || true
  echo
  echo "### path status summary"
  for h in "$out_dir"/*.headers; do
    printf '%s: ' "$(basename "$h")"
    awk 'BEGIN{last=""} /^HTTP\//{last=$0} END{print last}' "$h"
  done | sort
} > "$out_dir/summary.txt"

cat "$out_dir/summary.txt"
