#!/usr/bin/env bash
set -euo pipefail
delay="${1:-1400}"
cd "$(dirname "$0")"
sleep "$delay"
python3 proxy_client10.py prompt_internal_multiplex_bare.py.txt --timeout 900 --cooldown-retries 0
