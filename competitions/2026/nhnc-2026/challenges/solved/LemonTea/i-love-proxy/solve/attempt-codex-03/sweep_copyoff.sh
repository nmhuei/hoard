#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
ATT="solve/attempt-codex-03"
OUT="$ATT/sweep_copyoff.stdout"
: > "$OUT"
for off in $(seq 0 23); do
  FORCE_COPY_OFF="$off" python3 "$ATT/craft_full_gate_body.py" > "$ATT/gate03/sweep_copyoff_${off}.craft"
  "./$ATT/run_stage_diag_image.sh" >/dev/null 2>&1 || true
  result="$(tr -d '\r' < "$ATT/gate03/stage_diag_image.out" | head -n 1)"
  printf 'copy_off=%02d result=%s\n' "$off" "$result" | tee -a "$OUT"
done
