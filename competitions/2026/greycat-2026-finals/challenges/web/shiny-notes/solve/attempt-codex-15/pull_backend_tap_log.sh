#!/usr/bin/env bash
set -euo pipefail

OUT="$(cd "$(dirname "$0")" && pwd)"
CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
NAME="${1:-backend_tap_$(date +%Y%m%d_%H%M%S).log}"
docker exec "$CONTAINER" sh -c 'cat /tmp/backend_tap.log 2>/dev/null || true' > "$OUT/$NAME"
echo "$OUT/$NAME"
