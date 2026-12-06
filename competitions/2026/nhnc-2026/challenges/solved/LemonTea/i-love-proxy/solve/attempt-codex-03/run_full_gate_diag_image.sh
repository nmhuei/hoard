#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
CHAL_DIR="$PWD"
ATT="solve/attempt-codex-03"
IMAGE="${1:-iloveproxy-courier-codex02:latest}"
LOCAL_FLAG="${LOCAL_FLAG:-NHNC{LOCAL_GATE_DIAG_NONCE_03}}"

docker run --rm -i --platform linux/amd64 \
  -v "$CHAL_DIR":/work -w /work \
  --entrypoint /bin/bash \
  "$IMAGE" -lc '
    set -euo pipefail
    ATT="solve/attempt-codex-03"
    BIN="$ATT/courier_payload_diag.elf"
    CAND="$ATT/gate03"
    OUT="$CAND/full_gate_diag_image.out"
    ERR="$CAND/full_gate_diag_image.err"
    printf "%s\n" "'"$LOCAL_FLAG"'" > /flag.txt
    chmod 400 /flag.txt
    set -a
    . "$CAND/env.sh"
    set +a
    env -i PATH=/usr/bin:/bin \
      HTTP_HOST="$HTTP_HOST" \
      PATH_INFO="$PATH_INFO" \
      CONTENT_LENGTH="$CONTENT_LENGTH" \
      CGI_STACK_STAGE="$CGI_STACK_STAGE" \
      COURIER_HEAD="$COURIER_HEAD" \
      "$BIN" < "$CAND/body.bin" > "$OUT" 2> "$ERR"
    printf "stdout:\n"
    cat "$OUT"
    printf "\nstderr:\n"
    cat "$ERR"
  '
