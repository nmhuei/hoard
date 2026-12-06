#!/usr/bin/env bash
set -euo pipefail

base="${1:-http://chal3.teagod.tech:9000}"
out_dir="$(cd "$(dirname "$0")" && pwd)/recon"
mkdir -p "$out_dir"

paths=(
  "/"
  "/robots.txt"
  "/favicon.ico"
  "/assets/"
  "/static/"
  "/component"
  "/components"
  "/component/"
  "/components/"
  "/preview"
  "/preview/"
  "/preview?path=/"
  "/preview?path=/"
  "/preview?file=/"
  "/preview?component=/"
  "/load"
  "/load/"
  "/loader"
  "/loader/"
  "/api"
  "/api/"
  "/api/preview"
  "/api/component"
  "/api/components"
  "/package.json"
  "/vite.svg"
  "/src/App.jsx"
  "/src/App.tsx"
  "/src/main.jsx"
  "/src/main.tsx"
)

printf 'base=%s\n' "$base" | tee "$out_dir/summary.txt"
for p in "${paths[@]}"; do
  safe="$(printf '%s' "$p" | sed 's#[/?&=:%]#_#g')"
  body="$out_dir/body_${safe}.txt"
  headers="$out_dir/headers_${safe}.txt"
  code="$(curl -sS -m 10 -L -D "$headers" -o "$body" -w '%{http_code}' "$base$p" || true)"
  bytes="$(wc -c < "$body" | tr -d ' ')"
  ctype="$(awk 'BEGIN{IGNORECASE=1}/^content-type:/{print $0}' "$headers" | tail -1 | tr -d '\r')"
  printf '%-32s code=%s bytes=%s %s\n' "$p" "$code" "$bytes" "$ctype" | tee -a "$out_dir/summary.txt"
done

printf '\nInteresting body snippets:\n' | tee -a "$out_dir/summary.txt"
for f in "$out_dir"/body_*.txt; do
  if rg -i 'flag|NHNC|component|preview|loader|script|vite|react|vue|svelte|import|href|src|api|auth|vault|path' "$f" >/dev/null 2>&1; then
    printf '\n== %s ==\n' "$(basename "$f")" | tee -a "$out_dir/summary.txt"
    rg -n -i 'flag|NHNC|component|preview|loader|script|vite|react|vue|svelte|import|href|src|api|auth|vault|path' "$f" | head -40 | tee -a "$out_dir/summary.txt"
  fi
done
