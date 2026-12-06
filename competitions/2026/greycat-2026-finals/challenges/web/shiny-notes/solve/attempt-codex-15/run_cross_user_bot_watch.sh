#!/usr/bin/env bash
set -euo pipefail

OUT="$(cd "$(dirname "$0")" && pwd)"
CONTAINER="${CONTAINER:-shiny-notes-local-tapped-15}"
MARKER="__xss_cross_user_attempt15__"

docker logs "$CONTAINER" > "$OUT/cross_user_bot_watch_logs_before.out" 2>&1 || true
docker cp "$OUT/cross_user_bot_watch.py" "$CONTAINER:/tmp/cross_user_bot_watch.py"
docker exec "$CONTAINER" /opt/venv/bin/python /tmp/cross_user_bot_watch.py \
  --base "https://127.0.0.1:443" \
  --marker "$MARKER" | tee "$OUT/cross_user_bot_watch_seed.out"
sleep 25
docker logs "$CONTAINER" > "$OUT/cross_user_bot_watch_logs_after.out" 2>&1 || true
{
  echo "marker=$MARKER"
  echo "grep_results:"
  grep -n "$MARKER" "$OUT/cross_user_bot_watch_logs_after.out" || true
  echo "recent_bot_lines:"
  grep -n "\\[bot\\]" "$OUT/cross_user_bot_watch_logs_after.out" | tail -10 || true
} | tee "$OUT/cross_user_bot_watch_summary.out"
