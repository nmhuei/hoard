#!/usr/bin/env bash
set -euo pipefail
host="$1"; port="$2"; mode="${3:-normal}"
apt-get update >/tmp/apt-update.log
apt-get install -y --no-install-recommends xvfb xauth x11-utils netpbm libgtk-3-0 libnss3 libasound2 libatk-bridge2.0-0 libxss1 libgbm1 >/tmp/apt-electron-deps.log
cd /work
export R3CHAT_HOST="$host"
export R3CHAT_PORT="$port"
export ELECTRON_DISABLE_SANDBOX=1
export XDG_CONFIG_HOME=/work/solve/attempt-codex-01/electron-home/config
export XDG_CACHE_HOME=/work/solve/attempt-codex-01/electron-home/cache
mkdir -p /work/solve/attempt-codex-01/electron-home
if [[ "$mode" == bot ]]; then export R3CHAT_BOT=1; fi
xvfb-run -a --server-args='-screen 0 1280x800x24' /work/solve/attempt-codex-01/deb-root/opt/R3Chat/r3chat-client --no-sandbox --disable-gpu --enable-logging=stderr --v=1 > /work/solve/attempt-codex-01/electron-${mode}.out 2>&1 &
pid=$!
echo "pid=$pid"
sleep 12
xwininfo -root -tree > /work/solve/attempt-codex-01/electron-${mode}-xwininfo.txt 2>&1 || true
xwd -root -silent | xwdtopnm 2>/tmp/xwdtopnm.err | pnmtopng > /work/solve/attempt-codex-01/electron-${mode}-screen.png 2>/tmp/pnmtopng.err || true
kill "$pid" 2>/dev/null || true
wait "$pid" 2>/dev/null || true
