#!/usr/bin/env bash
set -euo pipefail

ATTEMPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE="${1:?usage: run_crypto_remote.sh <instance-url> [samples]}"
SAMPLES="${2:-24}"
python3 -m pip install --quiet -r "$ATTEMPT_DIR/workcopy/dist/requirements.txt" fpylll cysignals
python3 "$ATTEMPT_DIR/crypto_nonce_recover.py" "$BASE" --samples "$SAMPLES" --scale-bits 384,383,385,382,386
