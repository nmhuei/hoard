#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-03"
OUT="$ATTEMPT/deep_auth_cookie_probe"
RUNTIME="$OUT/runtime"
IMAGE="whcms-codex03-init:latest"
NAME="whcms-codex03-deep-auth"
TIMEOUT="/Users/jeromequeck/CTF/toolkit/run-timeout"
KNOWN_READER_HASH="c060a96bb165008e8cc72c309ab4359e3f3e2951d460250fe1c4e34c74bf998f"

rm -rf "$OUT"
mkdir -p "$RUNTIME"/{data,config,logs,uploads,run} "$OUT"
cp "$ATTEMPT/docker_runtime_samples/run-0/data/whcms.sqlite" "$RUNTIME/data/whcms.sqlite"
cp "$ATTEMPT/docker_runtime_samples/run-0/data/admin-note.txt" "$RUNTIME/data/admin-note.txt"
cp "$ATTEMPT/docker_runtime_samples/run-0/config/uov_meta.json" "$RUNTIME/config/uov_meta.json"
cp "$ATTEMPT/docker_runtime_samples/run-0/config/uov_public.bin" "$RUNTIME/config/uov_public.bin"
cp "$ATTEMPT/docker_runtime_samples/run-0/run/uov_private.json" "$RUNTIME/run/uov_private.json"
cp "$ATTEMPT/docker_runtime_samples/run-0/run/signer_secret" "$RUNTIME/run/signer_secret"

sqlite3 "$RUNTIME/data/whcms.sqlite" \
  "update users set password_hash='$KNOWN_READER_HASH' where username='reader';"

python3 "$ATTEMPT/patch_web_deep_auth.py" > "$OUT/patch.out"
docker rm -f "$NAME" >/dev/null 2>&1 || true

"$TIMEOUT" 60 docker run --name "$NAME" --rm --platform linux/amd64 \
  -p 127.0.0.1:18083:3000 \
  -v "$PWD":/work \
  -v "$PWD/$RUNTIME/data":/app/data \
  -v "$PWD/$RUNTIME/config":/app/config \
  -v "$PWD/$RUNTIME/logs":/app/logs \
  -v "$PWD/$RUNTIME/uploads":/app/uploads \
  -v "$PWD/$RUNTIME/run":/run/whcms \
  -e WHCMS_AUTH_TRACE_OUT=/work/$OUT/trace.jsonl \
  --entrypoint /bin/bash \
  "$IMAGE" -lc 'set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms /work/'"$OUT"'; gosu whcms /app/bin/whcms-signer > /work/'"$OUT"'/signer.stdout 2> /work/'"$OUT"'/signer.stderr & gosu whcms /work/'"$ATTEMPT"'/whcms-web-deep-auth' \
  > "$OUT/web.stdout" 2> "$OUT/web.stderr" &
pid=$!

ready=0
for _ in $(seq 1 60); do
  if curl -fsS http://127.0.0.1:18083/ >/dev/null 2>&1; then
    ready=1
    break
  fi
  sleep 0.25
done
echo "ready=$ready" > "$OUT/ready.txt"
if [[ "$ready" != 1 ]]; then
  docker logs "$NAME" > "$OUT/docker.logs" 2>&1 || true
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  wait "$pid" >/dev/null 2>&1 || true
  exit 1
fi

python3 "$ATTEMPT/probe_http_auth_semantics.py" | tee "$OUT/probe.stdout"

sleep 1
docker rm -f "$NAME" >/dev/null 2>&1 || true
wait "$pid" >/dev/null 2>&1 || true

python3 "$ATTEMPT/summarize_deep_auth_probe.py" | tee "$OUT/summary.out"
