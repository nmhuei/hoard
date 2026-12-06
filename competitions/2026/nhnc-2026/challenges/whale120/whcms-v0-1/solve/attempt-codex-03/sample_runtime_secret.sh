#!/bin/sh
set -eu
cd /work/solve/attempt-codex-03/work/dist-extract/dist
OUT=/work/solve/attempt-codex-03/runtime_samples
mkdir -p "$OUT"

for i in 1 2 3; do
  R="$OUT/run-$i"
  rm -rf "$R"
  mkdir -p "$R/app/data" "$R/app/config" "$R/run/whcms" "$R/app/uploads" "$R/app/logs"
  export APP_ROOT="$R/app"
  export DATA_DIR="$R/app/data"
  export CONFIG_DIR="$R/app/config"
  export LOG_DIR="$R/app/logs"
  export UPLOAD_DIR="$R/app/uploads"
  export DB_PATH="$R/app/data/whcms.sqlite"
  export PUBLIC_KEY_PATH="$R/app/config/uov_public.bin"
  export PRIVATE_KEY_PATH="$R/run/whcms/uov_private.json"
  export SIGNER_SECRET_PATH="$R/run/whcms/signer_secret"
  export SIGNER_URL="http://127.0.0.1:9100"
  export HTTP_PORT=3000
  export SIGNER_PORT=9100
  export WS_SOCKET_PATH="$R/run/whcms/whws.sock"
  ./bin/whcms-init > "$R/whcms-init.stdout" 2> "$R/whcms-init.stderr" || {
    code=$?
    echo "whcms-init failed run=$i code=$code"
    cat "$R/whcms-init.stderr"
    exit "$code"
  }
  python3 /work/solve/attempt-codex-03/summarize_runtime_sample.py "$R" > "$R/summary.json"
  cat "$R/summary.json"
done
