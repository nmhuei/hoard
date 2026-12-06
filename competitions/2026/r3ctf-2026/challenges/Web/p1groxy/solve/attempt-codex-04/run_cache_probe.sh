#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

LOG_DIR="$PWD/logs"
mkdir -p "$LOG_DIR"

cd src
python3 -m venv services/warehousehub/.venv
. services/warehousehub/.venv/bin/activate
pip install -q -r services/warehousehub/requirements.txt
make >"$LOG_DIR/make.log" 2>&1

P1GROXY_LISTEN_HOST=127.0.0.1 \
P1GROXY_LISTEN_PORT=8080 \
P1GROXY_CACHE_CAPACITY_BYTES=65536 \
P1GROXY_CACHE_MAX_OBJECT_BYTES=524288 \
WAREHOUSEHUB_BIND=127.0.0.1:15081 \
WAREHOUSEHUB_WORKERS=1 \
./deploy/run-local.sh >"$LOG_DIR/service.log" 2>&1 &
svc_pid=$!

cleanup() {
  kill "$svc_pid" >/dev/null 2>&1 || true
  wait "$svc_pid" >/dev/null 2>&1 || true
}
trap cleanup EXIT

cd ..
python3 cache_probe.py > cache_probe_stdout.json
python3 cache_key_collapse_probe.py > cache_key_collapse_stdout.json
python3 cache_pipeline_probe.py > cache_pipeline_stdout.json
python3 framework_surface_probe.py > framework_surface_stdout.json
python3 deploy_boundary_probe.py > deploy_boundary_stdout.json
python3 header_origin_probe.py > header_origin_stdout.json
