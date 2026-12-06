#!/usr/bin/env bash
set -euo pipefail

attempt_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
challenge_dir="$(cd "$attempt_dir/../.." && pwd)"
out_dir="$attempt_dir/inputs"

mkdir -p "$out_dir"
unzip -o "$challenge_dir/handout/attachment.zip" -d "$out_dir" > "$attempt_dir/unzip.log"
find "$out_dir" -maxdepth 3 -type f -print | sort > "$attempt_dir/inputs_manifest.txt"
