#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-03"
DIST="$ATTEMPT/work/dist-extract/dist"
OUT="$ATTEMPT/docker_runtime_samples"
IMAGE="whcms-codex03-init:latest"
BOX="/Users/jeromequeck/CTF/sandbox/box"
TIMEOUT="/Users/jeromequeck/CTF/toolkit/run-timeout"

mkdir -p "$OUT"

if [ ! -d "$DIST" ]; then
  echo "missing extracted dist at $DIST" >&2
  exit 2
fi

echo "[+] building challenge image $IMAGE"
"$BOX" --build "$DIST" -t "$IMAGE" > "$OUT/docker-build.log" 2>&1

for i in 0 1 2 3 4; do
  RUN="$OUT/run-$i"
  NAME="whcms-codex03-init-$i"
  rm -rf "$RUN"
  mkdir -p "$RUN"/{data,config,logs,uploads,run}
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  echo "[+] init sample $i"
  set +e
  "$TIMEOUT" 180 docker run --name "$NAME" --rm --platform linux/amd64 \
    -v "$PWD/$RUN/data":/app/data \
    -v "$PWD/$RUN/config":/app/config \
    -v "$PWD/$RUN/logs":/app/logs \
    -v "$PWD/$RUN/uploads":/app/uploads \
    -v "$PWD/$RUN/run":/run/whcms \
    --entrypoint /bin/bash \
    "$IMAGE" -lc 'set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms; gosu whcms /app/bin/whcms-init; find /app/data /app/config /app/logs /run/whcms -maxdepth 2 -type f -printf "%p %s bytes\n"' \
    > "$RUN/docker-run.out" 2> "$RUN/docker-run.err"
  rc=$?
  set -e
  echo "$rc" > "$RUN/exit-code.txt"
  if [ "$rc" -eq 124 ]; then
    docker rm -f "$NAME" >/dev/null 2>&1 || true
  fi
  if [ "$rc" -ne 0 ]; then
    echo "docker init sample $i failed rc=$rc" >&2
    cat "$RUN/docker-run.err" >&2
    exit "$rc"
  fi
done

python3 "$ATTEMPT/summarize_docker_runtime_samples.py" "$OUT" | tee "$OUT/summary.out"
