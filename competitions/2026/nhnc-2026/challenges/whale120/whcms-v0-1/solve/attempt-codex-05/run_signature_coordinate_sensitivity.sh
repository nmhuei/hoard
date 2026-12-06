#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
ATT="solve/attempt-codex-05"
OUT="$ATT/signature_coordinate_sensitivity"
mkdir -p "$OUT" "$ATT/runtime"

/Users/jeromequeck/CTF/sandbox/box "$PWD" bash -lc '
  set -euo pipefail
  cd /work
  BIN=solve/attempt-codex-05/runtime/dist/bin/whcms-web
  if [ ! -x "$BIN" ]; then
    mkdir -p solve/attempt-codex-05/runtime
    unzip -q handout/dist.zip "dist/bin/whcms-web" -d solve/attempt-codex-05/runtime
    chmod +x "$BIN"
  fi
  PKG_EXECPATH=PKG_INVOKE_NODEJS "$BIN" solve/attempt-codex-05/signature_coordinate_sensitivity.js \
    > solve/attempt-codex-05/signature_coordinate_sensitivity/stdout.txt \
    2> solve/attempt-codex-05/signature_coordinate_sensitivity/stderr.txt
'

python3 - <<'PY'
import json
from pathlib import Path
out = Path("solve/attempt-codex-05/signature_coordinate_sensitivity")
summary = json.loads((out / "summary.json").read_text())
print(json.dumps(summary, indent=2))
PY
