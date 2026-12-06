#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
ATT="solve/attempt-codex-03"
OUT="$ATT/sweep_stage_params.stdout"
: > "$OUT"
for slide in 0 8 16; do
  for slot in 0 1 2 3; do
    FORCE_STAGE_SLIDE="$slide" FORCE_STAGE_SLOT="$slot" python3 "$ATT/craft_full_gate_body.py" > "$ATT/gate03/sweep_stage_${slide}_${slot}.craft"
    "./$ATT/run_stage_diag_image.sh" >/dev/null 2>&1 || true
    result="$(tr -d '\r' < "$ATT/gate03/stage_diag_image.out" | head -n 1)"
    printf 'stage_slide=%02d slot=%d result=%s\n' "$slide" "$slot" "$result" | tee -a "$OUT"
  done
done
