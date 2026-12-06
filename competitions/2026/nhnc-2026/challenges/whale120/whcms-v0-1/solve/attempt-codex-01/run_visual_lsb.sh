#!/usr/bin/env bash
set -euo pipefail

cd /work
ATTEMPT="solve/attempt-codex-01"
mkdir -p "$ATTEMPT"

python3 "$ATTEMPT/visual_lsb_scan.py" \
  --root /work \
  --attempt "$ATTEMPT" \
  | tee "$ATTEMPT/visual_lsb_scan.log"

python3 "$ATTEMPT/visual_palette_scan.py" \
  --root /work \
  --attempt "$ATTEMPT" \
  | tee "$ATTEMPT/visual_palette_scan.log"

python3 "$ATTEMPT/multiwidth_plane_scan.py" \
  --root /work \
  --attempt "$ATTEMPT" \
  | tee "$ATTEMPT/multiwidth_plane_scan.log"
