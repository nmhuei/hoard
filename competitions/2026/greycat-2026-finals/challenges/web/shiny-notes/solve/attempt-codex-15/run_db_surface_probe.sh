#!/usr/bin/env bash
set -euo pipefail

OUT="$(cd "$(dirname "$0")" && pwd)"
CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
docker cp "$OUT/db_surface_probe.py" "$CONTAINER:/tmp/db_surface_probe.py"
docker exec "$CONTAINER" /opt/venv/bin/python /tmp/db_surface_probe.py | tee "$OUT/db_surface_probe.json"
