#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

ATTEMPT="solve/attempt-codex-03"
OUT="$ATTEMPT/module_dump"
RUNTIME="$OUT/runtime"
IMAGE="whcms-codex03-init:latest"
NAME="whcms-codex03-module-dump"
TIMEOUT="/Users/jeromequeck/CTF/toolkit/run-timeout"

rm -rf "$OUT"
mkdir -p "$RUNTIME"/{data,config,logs,uploads,run} "$OUT/dump"
cp "$ATTEMPT/docker_runtime_samples/run-0/data/whcms.sqlite" "$RUNTIME/data/whcms.sqlite"
cp "$ATTEMPT/docker_runtime_samples/run-0/data/admin-note.txt" "$RUNTIME/data/admin-note.txt"
cp "$ATTEMPT/docker_runtime_samples/run-0/config/uov_meta.json" "$RUNTIME/config/uov_meta.json"
cp "$ATTEMPT/docker_runtime_samples/run-0/config/uov_public.bin" "$RUNTIME/config/uov_public.bin"
cp "$ATTEMPT/docker_runtime_samples/run-0/run/uov_private.json" "$RUNTIME/run/uov_private.json"
cp "$ATTEMPT/docker_runtime_samples/run-0/run/signer_secret" "$RUNTIME/run/signer_secret"

python3 "$ATTEMPT/patch_web_module_dump.py" > "$OUT/patch.out"
docker rm -f "$NAME" >/dev/null 2>&1 || true

"$TIMEOUT" 20 docker run --name "$NAME" --rm --platform linux/amd64 \
  -p 127.0.0.1:18082:3000 \
  -v "$PWD":/work \
  -v "$PWD/$RUNTIME/data":/app/data \
  -v "$PWD/$RUNTIME/config":/app/config \
  -v "$PWD/$RUNTIME/logs":/app/logs \
  -v "$PWD/$RUNTIME/uploads":/app/uploads \
  -v "$PWD/$RUNTIME/run":/run/whcms \
  -e WHCMS_DUMP_OUT=/work/$OUT/dump \
  --entrypoint /bin/bash \
  "$IMAGE" -lc 'set -euo pipefail; chown -R whcms:whcms /app/data /app/config /app/logs /app/uploads /run/whcms /work/'"$OUT"'/dump; gosu whcms /work/'"$ATTEMPT"'/whcms-web-module-dump' \
  > "$OUT/docker.stdout" 2> "$OUT/docker.stderr" &
pid=$!

for _ in $(seq 1 30); do
  if curl -fsS http://127.0.0.1:18082/ >/dev/null 2>&1; then
    break
  fi
  sleep 0.3
done

curl -sS http://127.0.0.1:18082/ > "$OUT/root.html" || true
curl -sS http://127.0.0.1:18082/login > "$OUT/login.html" || true
curl -sS http://127.0.0.1:18082/public-key > "$OUT/public-key.bin" || true
curl -sS http://127.0.0.1:18082/dashboard > "$OUT/dashboard.txt" || true
sleep 4
docker rm -f "$NAME" >/dev/null 2>&1 || true
wait "$pid" >/dev/null 2>&1 || true

find "$OUT/dump" -maxdepth 1 -type f -print | sort > "$OUT/dump_files.txt"
python3 "$ATTEMPT/summarize_module_dump.py" "$OUT" | tee "$OUT/summary.out"
