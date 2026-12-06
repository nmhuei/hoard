#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-03"
OUT="$ATTEMPT/hooked_init_trace"
IMAGE="whcms-codex03-init:latest"
TIMEOUT="/Users/jeromequeck/CTF/toolkit/run-timeout"

mkdir -p "$OUT"
python3 "$ATTEMPT/patch_init_hook.py" > "$OUT/patch.out"

RUN="$OUT/run"
NAME="whcms-codex03-hooked-init"
rm -rf "$RUN"
mkdir -p "$RUN"/{data,config,logs,uploads,run,tmp}
docker rm -f "$NAME" >/dev/null 2>&1 || true

set +e
"$TIMEOUT" 240 docker run --name "$NAME" --rm --platform linux/amd64 \
  -v "$PWD":/work \
  -v "$PWD/$RUN/data":/app/data \
  -v "$PWD/$RUN/config":/app/config \
  -v "$PWD/$RUN/logs":/app/logs \
  -v "$PWD/$RUN/uploads":/app/uploads \
  -v "$PWD/$RUN/run":/run/whcms \
  -e WHCMS_HOOK_LOG=/work/$RUN/tmp/hook.log \
  --entrypoint /bin/bash \
  "$IMAGE" -lc 'set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms /work/'"$RUN"'/tmp; gosu whcms /work/'"$ATTEMPT"'/whcms-init-hook; find /app/data /app/config /app/logs /run/whcms -maxdepth 2 -type f -printf "%p %s bytes\n"' \
  > "$RUN/docker-run.out" 2> "$RUN/docker-run.err"
rc=$?
set -e
echo "$rc" > "$RUN/exit-code.txt"
if [ "$rc" -eq 124 ]; then
  docker rm -f "$NAME" >/dev/null 2>&1 || true
fi
if [ "$rc" -ne 0 ]; then
  cat "$RUN/docker-run.err" >&2
  exit "$rc"
fi

python3 "$ATTEMPT/summarize_hooked_init_trace.py" "$RUN" | tee "$OUT/summary.out"
