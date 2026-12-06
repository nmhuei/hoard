#!/usr/bin/env bash
set -euo pipefail

token_file="/Users/jeromequeck/CTF/competitions/nhnc-2026/.token"
base="http://chal2.teagod.tech:8003"
out_dir="$(cd "$(dirname "$0")" && pwd)/instance"
mkdir -p "$out_dir"

if [ ! -s "$token_file" ]; then
  echo "missing token file" >&2
  exit 2
fi

token="$(tr -d '\r\n' < "$token_file")"
jar="$out_dir/cookies.txt"
curl -sS -L \
  -c "$jar" -b "$jar" \
  -D "$out_dir/create.headers" \
  -o "$out_dir/create.body" \
  --max-time 45 \
  --data-urlencode "token=$token" \
  --data-urlencode "captcha=" \
  "$base/create"

curl -sS \
  -b "$jar" \
  -D "$out_dir/session_root.headers" \
  -o "$out_dir/session_root.body" \
  --max-time 45 \
  "$base/"

python3 - "$out_dir/create.body" "$out_dir/session_root.body" > "$out_dir/extracted.txt" <<'PY'
import re, sys
from pathlib import Path
for p in sys.argv[1:]:
    body = Path(p).read_text(errors="replace")
    print(f"### {Path(p).name}")
    print(body[:3000])
    for m in re.finditer(r'https?://[^\s"<>]+', body):
        print("URL", m.group(0))
PY

cat "$out_dir/extracted.txt"
