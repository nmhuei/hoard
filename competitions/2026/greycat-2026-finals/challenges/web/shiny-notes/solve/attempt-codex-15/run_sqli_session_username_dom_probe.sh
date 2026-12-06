#!/usr/bin/env bash
set -euo pipefail

OUT="$(cd "$(dirname "$0")" && pwd)"
CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
docker cp "$OUT/sqli_session_username_dom_probe.py" "$CONTAINER:/tmp/sqli_session_username_dom_probe.py"
docker exec "$CONTAINER" /opt/venv/bin/python /tmp/sqli_session_username_dom_probe.py \
  --base "https://127.0.0.1:443" \
  --out "/tmp/sqli_session_username_dom_probe.json" | tee "$OUT/sqli_session_username_dom_probe.out"
docker cp "$CONTAINER:/tmp/sqli_session_username_dom_probe.json" "$OUT/sqli_session_username_dom_probe.json"
