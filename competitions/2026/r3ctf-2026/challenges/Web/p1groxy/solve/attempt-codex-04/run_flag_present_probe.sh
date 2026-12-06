#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

LOG_DIR="$PWD/logs"
mkdir -p "$LOG_DIR"
printf '%s\n' 'r3ctf{LOCAL_SENTINEL_FLAG_PRESENT_PROBE}' > /flag.txt
chmod 0444 /flag.txt

cd src
python3 -m venv services/warehousehub/.venv
. services/warehousehub/.venv/bin/activate
pip install -q -r services/warehousehub/requirements.txt
make >"$LOG_DIR/flag_present_make.log" 2>&1

P1GROXY_LISTEN_HOST=127.0.0.1 \
P1GROXY_LISTEN_PORT=8080 \
P1GROXY_CACHE_CAPACITY_BYTES=65536 \
P1GROXY_CACHE_MAX_OBJECT_BYTES=524288 \
WAREHOUSEHUB_BIND=127.0.0.1:15081 \
WAREHOUSEHUB_WORKERS=1 \
./deploy/run-local.sh >"$LOG_DIR/flag_present_service.log" 2>&1 &
svc_pid=$!

cleanup() {
  kill "$svc_pid" >/dev/null 2>&1 || true
  wait "$svc_pid" >/dev/null 2>&1 || true
}
trap cleanup EXIT

cd ..
python3 flag_present_probe.py > flag_present_stdout.json
python3 flag_path_corpus_probe.py > flag_path_corpus_stdout.json
python3 absolute_authority_probe.py > absolute_authority_stdout.json
