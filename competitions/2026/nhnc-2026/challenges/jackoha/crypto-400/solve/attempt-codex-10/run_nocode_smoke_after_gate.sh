#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sleep "${1:-720}"
python3 proxy_client10.py prompt_smoke10_nocode.txt --timeout 240 --cooldown-retries 0
