#!/usr/bin/env bash
set -euo pipefail
ulimit -S -v 1500000 || true
here="$(cd "$(dirname "$0")" && pwd)"
exec "$here/run_js_host.sh" "$@"
