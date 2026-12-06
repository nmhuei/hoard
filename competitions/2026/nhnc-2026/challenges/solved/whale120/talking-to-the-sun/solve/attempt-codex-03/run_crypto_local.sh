#!/usr/bin/env bash
set -euo pipefail

ATTEMPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 -m pip install --quiet -r "$ATTEMPT_DIR/workcopy/dist/requirements.txt" fpylll cysignals
python3 "$ATTEMPT_DIR/crypto_nonce_recover.py" --local --samples "${1:-24}" --scale-bits "${2:-384,383,385,382,386}"
