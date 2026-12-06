#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."

RUN="solve/attempt-codex-02/work/member-process-test"
IMAGE="whcms-codex02-init:latest"

docker run --rm --platform linux/amd64 \
  -v "$PWD/$RUN/data":/app/data \
  -v "$PWD/$RUN/config":/app/config \
  -v "$PWD/$RUN/logs":/app/logs \
  -v "$PWD/$RUN/uploads":/app/uploads \
  -v "$PWD/$RUN/run":/run/whcms \
  --entrypoint /bin/bash \
  "$IMAGE" -lc 'set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms; echo whws-start; gosu whcms /app/bin/whws'
