#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$ROOT/solve/attempt-codex-15"
IMAGE="shiny-notes-local:built"
CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
PORT="${PORT:-33185}"
FLAG_VALUE="${FLAG_VALUE:-grey{LOCAL_app_xss_attempt15}}"

if ! docker image inspect "$IMAGE" >/dev/null 2>&1; then
  echo "[local_stack_tapped] missing $IMAGE; run local_stack.sh first" >&2
  exit 1
fi

if docker ps -a --format '{{.Names}}' | grep -Fxq "$CONTAINER"; then
  docker rm -f "$CONTAINER" >/dev/null
fi

echo "$FLAG_VALUE" > "$OUT/local_tapped_flag.txt"
echo "[local_stack_tapped] starting $CONTAINER on https://127.0.0.1:$PORT with FLAG=$FLAG_VALUE" | tee "$OUT/local_stack_tapped_start.out"
docker run -d \
  --name "$CONTAINER" \
  --platform linux/amd64 \
  --memory 1g \
  --cpus 1 \
  --cap-drop NET_RAW \
  --security-opt no-new-privileges:true \
  -e "FLAG=$FLAG_VALUE" \
  -p "$PORT:443" \
  -v "$OUT/varnish_tapped.vcl:/etc/varnish/default.vcl:ro" \
  -v "$OUT/supervisord_tapped.conf:/etc/supervisor/conf.d/supervisord.conf:ro" \
  -v "$OUT/backend_tap.py:/tmp/backend_tap.py:ro" \
  "$IMAGE" | tee -a "$OUT/local_stack_tapped_start.out"

echo "[local_stack_tapped] waiting for /login"
for _ in $(seq 1 120); do
  if curl -ksS --http1.1 --max-time 2 "https://127.0.0.1:$PORT/login" >/dev/null; then
    break
  fi
  sleep 1
done

curl -ksSI --http1.1 "https://127.0.0.1:$PORT/login" | tee "$OUT/local_stack_tapped_ready.out"
docker logs --tail 120 "$CONTAINER" > "$OUT/local_stack_tapped_logs_initial.out" 2>&1 || true
echo "[local_stack_tapped] ready"
