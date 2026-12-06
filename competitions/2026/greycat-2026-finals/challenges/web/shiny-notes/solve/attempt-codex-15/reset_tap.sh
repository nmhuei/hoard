#!/usr/bin/env bash
set -euo pipefail

CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
docker exec "$CONTAINER" sh -c ': > /tmp/backend_tap.log'
echo "reset /tmp/backend_tap.log in $CONTAINER"
