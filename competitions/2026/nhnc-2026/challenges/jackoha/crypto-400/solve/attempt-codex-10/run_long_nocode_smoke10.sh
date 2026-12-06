#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 proxy_client10.py prompt_smoke10_nocode.txt --timeout 720 --cooldown-retries 0
