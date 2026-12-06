#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "usage: $0 <run-name>" >&2
  exit 2
fi

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-02"
OUT="$ATTEMPT/work/docker-init-samples"
IMAGE="whcms-codex02-init:latest"
NAME="whcms-codex02-$1"
RUN="$OUT/$1"
TIMEOUT="/Users/jeromequeck/CTF/toolkit/run-timeout"

rm -rf "$RUN"
mkdir -p "$RUN"/{data,config,logs,uploads,run}
docker rm -f "$NAME" >/dev/null 2>&1 || true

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

if [ "$rc" -eq 124 ]; then
  docker rm -f "$NAME" >/dev/null 2>&1 || true
fi
echo "$rc" > "$RUN/exit-code.txt"
exit "$rc"
