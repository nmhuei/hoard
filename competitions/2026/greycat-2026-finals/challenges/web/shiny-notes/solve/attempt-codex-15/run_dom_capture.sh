#!/usr/bin/env bash
set -euo pipefail

OUT="$(cd "$(dirname "$0")" && pwd)"
CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
docker cp "$OUT/dom_capture_playwright.py" "$CONTAINER:/tmp/dom_capture_playwright.py"
docker exec "$CONTAINER" /opt/venv/bin/python /tmp/dom_capture_playwright.py \
  --base "https://127.0.0.1:443" \
  --out "/tmp/dom_capture.json" | tee "$OUT/dom_capture.out"
docker cp "$CONTAINER:/tmp/dom_capture.json" "$OUT/dom_capture.json"
