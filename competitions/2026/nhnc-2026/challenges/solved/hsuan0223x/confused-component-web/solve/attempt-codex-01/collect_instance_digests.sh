#!/usr/bin/env bash
set -euo pipefail

attempt_dir="$(cd "$(dirname "$0")" && pwd)"
out_dir="$attempt_dir/instance_digests"
mkdir -p "$out_dir"

for i in 1 2; do
  "$attempt_dir/create_instance.sh" > "$out_dir/create_$i.log"
  url="$(rg -o 'http://chal3\.teagod\.tech:[0-9]+' "$out_dir/create_$i.log" | head -1)"
  if [[ -z "$url" ]]; then
    echo "no url for instance $i" >&2
    exit 1
  fi
  echo "$url" | tee "$out_dir/url_$i.txt"
  curl -sS -m 10 "$url/api/info" | tee "$out_dir/info_$i.json"
  curl -sS -m 10 "$url/assets/manual.css;name=auth;handler=component" -o "$out_dir/auth_$i.wasm"
  python3 - "$out_dir/auth_$i.wasm" <<'PY' | tee "$out_dir/digest_$i.txt"
import sys
from pathlib import Path
b=Path(sys.argv[1]).read_bytes()
p=b.index(b"CCVM1@")
print(b[p+9:p+73].hex())
PY
done

python3 "$attempt_dir/test_digest_team_masks.py" "$(cat "$out_dir/url_1.txt")" "$(cat "$out_dir/url_2.txt")"
