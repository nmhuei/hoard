#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:34176}"
out_dir="$(cd "$(dirname "$0")" && pwd)/direct_verify_lengths"
mkdir -p "$out_dir"

payloads=(
  "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
  "NHNC{AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA}"
  "256843b101904abb8fe17a6d52960de5AAAAAAAAAAAAAAAA"
)
proofs=(
  "BBBBBBBBBBBBBBBB"
  "0000000000000000"
  "00000000000000000000000000000000"
)

{
  printf 'base=%s\n' "$base"
  i=0
  for payload in "${payloads[@]}"; do
    for proof in "${proofs[@]}"; do
      i=$((i + 1))
      ep="$(python3 -c 'import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' "$payload")"
      ef="$(python3 -c 'import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' "$proof")"
      url="/assets/manual.css;name=auth;handler=component;payload=$ep;proof=$ef"
      body="$out_dir/$(printf '%02d' "$i").body"
      headers="$out_dir/$(printf '%02d' "$i").headers"
      : > "$body"; : > "$headers"
      code="$(curl -sS -m 5 -D "$headers" -o "$body" -w '%{http_code}' "$base$url" || true)"
      printf '\ncase=%02d payload_len=%d proof_len=%d code=%s bytes=%s\n' "$i" "${#payload}" "${#proof}" "$code" "$(wc -c < "$body" | tr -d ' ')"
      awk 'BEGIN{IGNORECASE=1}/^(HTTP|Content-Type|Content-Length)/{print}' "$headers"
      LC_ALL=C tr '\n' ' ' < "$body" | head -c 500
      printf '\n'
    done
  done
} | tee "$out_dir/summary.txt"
