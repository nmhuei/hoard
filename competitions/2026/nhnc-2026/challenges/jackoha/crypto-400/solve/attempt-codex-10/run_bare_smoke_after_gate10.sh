#!/usr/bin/env bash
set -euo pipefail
delay="${1:-540}"
cd "$(dirname "$0")"
sleep "$delay"
python3 proxy_client10.py prompt_smoke10_bare.py.txt --timeout 720 --cooldown-retries 0
