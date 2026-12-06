#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:9000}"
attempt_dir="$(cd "$(dirname "$0")" && pwd)"
jar="$attempt_dir/instance/cookies.txt"
out_dir="$attempt_dir/instance_destroy"
mkdir -p "$out_dir"

if [[ ! -s "$jar" ]]; then
  echo "missing instancer cookie jar" >&2
  exit 2
fi

body="$out_dir/destroy.body.txt"
headers="$out_dir/destroy.headers.txt"
code="$(curl -sS -m 30 -D "$headers" -o "$body" -w '%{http_code}' -b "$jar" -c "$jar" -X POST "$base/destroy" || true)"
printf 'destroy_code=%s\n' "$code" | tee "$out_dir/summary.txt"
printf 'body_bytes=%s\n' "$(wc -c < "$body" | tr -d ' ')" | tee -a "$out_dir/summary.txt"
sed -n '1,120p' "$body" | tee -a "$out_dir/summary.txt"
