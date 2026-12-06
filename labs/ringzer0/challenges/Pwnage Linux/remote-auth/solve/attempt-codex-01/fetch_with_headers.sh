#!/usr/bin/env bash
set -euo pipefail
cd /work
mkdir -p handout
url="https://ringzer0ctf.com/files/5925aa85f2884be6e84cda12342d4d2b.zip"
curl -L --max-time 20 \
  -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36" \
  -H "Referer: https://ringzer0ctf.com/challenges/181" \
  -H "Accept: application/zip,application/octet-stream,*/*" \
  -D solve/attempt-codex-01/fetch_with_headers.headers \
  -o solve/attempt-codex-01/fetch_with_headers.body \
  "$url"
file solve/attempt-codex-01/fetch_with_headers.body
wc -c solve/attempt-codex-01/fetch_with_headers.body
md5sum solve/attempt-codex-01/fetch_with_headers.body || true
