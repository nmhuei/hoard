#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:9000}"
out_dir="$(cd "$(dirname "$0")" && pwd)/instancer_probe"
mkdir -p "$out_dir"

try_post() {
  local name="$1"
  local data="$2"
  local body="$out_dir/${name}.body.txt"
  local headers="$out_dir/${name}.headers.txt"
  local code
  code="$(curl -sS -m 15 -L -D "$headers" -o "$body" -w '%{http_code}' -X POST "$base/create" -d "$data" || true)"
  printf '%s code=%s bytes=%s\n' "$name" "$code" "$(wc -c < "$body" | tr -d ' ')"
  sed -n '1,80p' "$body"
  printf '\n'
}

try_get() {
  local path="$1"
  local safe
  safe="$(printf '%s' "$path" | sed 's#[/?&=:%]#_#g')"
  local body="$out_dir/get_${safe}.body.txt"
  local headers="$out_dir/get_${safe}.headers.txt"
  local code
  code="$(curl -sS -m 15 -L -D "$headers" -o "$body" -w '%{http_code}' "$base$path" || true)"
  printf 'GET %s code=%s bytes=%s\n' "$path" "$code" "$(wc -c < "$body" | tr -d ' ')"
  sed -n '1,80p' "$body"
  printf '\n'
}

try_post empty 'token=&captcha='
try_post dummy 'token=dummy&captcha='
try_get '/create'
try_get '/status'
try_get '/instances'
try_get '/health'
