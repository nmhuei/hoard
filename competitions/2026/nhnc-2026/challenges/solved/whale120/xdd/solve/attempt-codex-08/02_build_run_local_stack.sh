#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

ROOT="$(pwd)"
CHALLENGE="$(cd ../.. && pwd)"
WORK="$ROOT/work"
DIST="$WORK/handout_copy/dist"
IMAGE="xdd-codex08"
NAME="xdd-codex08-local"
APP_PORT="${APP_PORT:-18080}"
REVIEW_PORT="${REVIEW_PORT:-18081}"

mkdir -p "$WORK/handout_copy"
if [ ! -d "$DIST" ]; then
  unzip -q "$CHALLENGE/handout/dist.zip" -d "$WORK/handout_copy"
fi

export DOCKER_HOST="${DOCKER_HOST:-unix://$HOME/.colima/default/docker.sock}"
/Users/jeromequeck/CTF/sandbox/box --build "$DIST" -t "$IMAGE" 2>&1 | tee 02_build.log

docker rm -f "$NAME" >/dev/null 2>&1 || true
docker run -d --name "$NAME" --platform linux/amd64 \
  -e PRIVATE_RECEIPT='NHNC{codex08_local_receipt_dom_clobber}' \
  -e STAMP_DIFFICULTY=1 \
  -p "${APP_PORT}:8080" \
  -p "${REVIEW_PORT}:8081" \
  "$IMAGE" | tee 02_container_id.txt

for _ in $(seq 1 50); do
  if curl -fsS "http://127.0.0.1:${APP_PORT}/" >/dev/null 2>&1 \
    && curl -fsS "http://127.0.0.1:${REVIEW_PORT}/" >/dev/null 2>&1; then
    {
      echo "ready app=http://127.0.0.1:${APP_PORT}"
      echo "ready review=http://127.0.0.1:${REVIEW_PORT}"
      echo "internal review url prefix=http://127.0.0.1:8080"
      echo "container=$NAME"
    } | tee 02_run.out
    exit 0
  fi
  sleep 0.4
done

docker logs "$NAME" > 02_container_boot.log 2>&1 || true
echo "stack did not become ready" | tee 02_run.out
exit 1
