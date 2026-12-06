#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-02"
DIST="$ATTEMPT/work/handout-extract/dist"
OUT="$ATTEMPT/work/docker-init-samples"
IMAGE="whcms-codex02-init:latest"
BOX="/Users/jeromequeck/CTF/sandbox/box"

mkdir -p "$OUT"

if [ ! -d "$DIST" ]; then
  echo "missing extracted dist at $DIST" >&2
  exit 2
fi

echo "[+] building challenge image $IMAGE"
"$BOX" --build "$DIST" -t "$IMAGE" > "$OUT/docker-build.log" 2>&1

for i in 0 1 2; do
  RUN="$OUT/run-$i"
  rm -rf "$RUN"
  mkdir -p "$RUN"/{data,config,logs,uploads,run}
  echo "[+] init sample $i"
  docker run --rm --platform linux/amd64 \
    -v "$PWD/$RUN/data":/app/data \
    -v "$PWD/$RUN/config":/app/config \
    -v "$PWD/$RUN/logs":/app/logs \
    -v "$PWD/$RUN/uploads":/app/uploads \
    -v "$PWD/$RUN/run":/run/whcms \
    --entrypoint /bin/bash \
    "$IMAGE" -lc 'set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms; gosu whcms /app/bin/whcms-init; find /app/data /app/config /app/logs /run/whcms -maxdepth 2 -type f -printf "%p %s bytes\n"' \
    > "$RUN/docker-run.out" 2> "$RUN/docker-run.err"
done

python3 "$ATTEMPT/summarize_docker_init_samples.py" "$OUT" | tee "$OUT/summary.out"
