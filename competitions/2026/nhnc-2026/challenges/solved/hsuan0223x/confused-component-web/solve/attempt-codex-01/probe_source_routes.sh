#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:34148}"
out_dir="$(cd "$(dirname "$0")" && pwd)/source_routes"
mkdir -p "$out_dir"

paths=(
  "/app.py"
  "/server.py"
  "/main.py"
  "/index.py"
  "/source"
  "/source.py"
  "/src"
  "/src/"
  "/.git/HEAD"
  "/Dockerfile"
  "/docker-compose.yml"
  "/requirements.txt"
  "/pyproject.toml"
  "/README.md"
  "/assets/app.py"
  "/assets/server.py"
  "/assets/auth.wasm"
  "/assets/auth"
  "/assets/ccvm"
  "/assets/ccvm.py"
)

{
  printf 'base=%s\n' "$base"
  for p in "${paths[@]}"; do
    safe="$(printf '%s' "$p" | sed 's#[/.]#_#g')"
    body="$out_dir/${safe}.body"
    headers="$out_dir/${safe}.headers"
    : > "$body"; : > "$headers"
    code="$(curl -sS -m 10 --path-as-is -D "$headers" -o "$body" -w '%{http_code}' "$base$p" || true)"
    bytes="$(wc -c < "$body" | tr -d ' ')"
    ctype="$(awk 'BEGIN{IGNORECASE=1}/^Content-Type:/{print $0}' "$headers" | tr -d '\r' | tail -1)"
    printf '%-26s code=%s bytes=%s %s' "$p" "$code" "$bytes" "$ctype"
    if [[ "$bytes" -gt 0 && "$bytes" -le 500 ]]; then
      printf ' body='
      LC_ALL=C tr '\n' ' ' < "$body" | head -c 300
    fi
    printf '\n'
  done
} | tee "$out_dir/summary.txt"
