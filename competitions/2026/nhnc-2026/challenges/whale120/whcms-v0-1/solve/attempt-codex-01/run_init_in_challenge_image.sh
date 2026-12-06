#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ATTEMPT="$ROOT/solve/attempt-codex-01"
CTX="$ATTEMPT/visual_lsb_work/extract/dist"
OUT="$ATTEMPT/secret_provenance/docker_init_samples"
TAG="whcms-codex01-init:latest"
BOX="/Users/jeromequeck/CTF/sandbox/box"

mkdir -p "$OUT"
"$BOX" --build "$CTX" -t "$TAG"

for i in 0 1 2; do
  RUN="$OUT/run$i"
  rm -rf "$RUN"
  mkdir -p "$RUN"/{data,config,logs,uploads,run}
  chmod -R 0777 "$RUN"
  set +e
  docker run --rm --platform linux/amd64 \
    --user 10001:10001 \
    --entrypoint /app/bin/whcms-init \
    -e APP_ROOT=/app \
    -e DATA_DIR=/sample/data \
    -e CONFIG_DIR=/sample/config \
    -e LOG_DIR=/sample/logs \
    -e UPLOAD_DIR=/sample/uploads \
    -e DB_PATH=/sample/data/whcms.sqlite \
    -e PUBLIC_KEY_PATH=/sample/config/uov_public.bin \
    -e PRIVATE_KEY_PATH=/sample/run/uov_private.json \
    -e SIGNER_SECRET_PATH=/sample/run/signer_secret \
    -e SIGNER_URL=http://127.0.0.1:19100 \
    -e HTTP_PORT=18080 \
    -e SIGNER_PORT=19100 \
    -e WS_SOCKET_PATH=/sample/run/whws.sock \
    -v "$RUN/data":/sample/data \
    -v "$RUN/config":/sample/config \
    -v "$RUN/logs":/sample/logs \
    -v "$RUN/uploads":/sample/uploads \
    -v "$RUN/run":/sample/run \
    "$TAG" >"$RUN/stdout.log" 2>"$RUN/stderr.log"
  rc=$?
  set -e
  printf 'run%d rc=%s\n' "$i" "$rc"
  if [ -f "$RUN/run/signer_secret" ]; then
    printf '  signer_secret='
    python3 - "$RUN/run/signer_secret" <<'PY'
import pathlib, sys, hashlib
p=pathlib.Path(sys.argv[1])
b=p.read_bytes()
print({"size":len(b),"repr":b.decode("latin1","replace"),"hex":b.hex(),"sha256":hashlib.sha256(b).hexdigest()})
PY
  fi
  if [ -s "$RUN/stderr.log" ]; then
    tail -n 6 "$RUN/stderr.log" | sed 's/^/  stderr: /'
  fi
done

python3 "$ATTEMPT/summarize_init_samples.py" "$ROOT" "$OUT" | tee "$OUT/summary.txt"
