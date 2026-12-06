#!/usr/bin/env bash
set -euo pipefail

cd /work
if ! command -v node >/dev/null 2>&1; then
  export DEBIAN_FRONTEND=noninteractive
  apt-get update
  apt-get install -y nodejs
fi

node solve/attempt-codex-01/vm_hook_realtime.js /work solve/attempt-codex-01
