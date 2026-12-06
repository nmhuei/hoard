#!/usr/bin/env bash
set -euo pipefail
host="$1"; port="$2"; mode="${3:-bot}"
apt-get update >/tmp/apt-update.log
apt-get install -y --no-install-recommends xvfb xauth x11-apps netpbm curl libgtk-3-0 libnss3 libasound2 libatk-bridge2.0-0 libxss1 libgbm1 >/tmp/apt-cdp-deps.log
cd /work
export DISPLAY=:99
Xvfb :99 -screen 0 1280x800x24 >/work/solve/attempt-codex-01/xvfb-${mode}.log 2>&1 &
xvfb_pid=$!
sleep 1
export R3CHAT_HOST="$host" R3CHAT_PORT="$port" ELECTRON_DISABLE_SANDBOX=1
export XDG_CONFIG_HOME=/work/solve/attempt-codex-01/electron-cdp-home/config
export XDG_CACHE_HOME=/work/solve/attempt-codex-01/electron-cdp-home/cache
mkdir -p /work/solve/attempt-codex-01/electron-cdp-home
if [[ "$mode" == bot ]]; then export R3CHAT_BOT=1; fi
/work/solve/attempt-codex-01/deb-root/opt/R3Chat/r3chat-client --no-sandbox --disable-gpu --remote-debugging-port=9222 --enable-logging=stderr --v=0 > /work/solve/attempt-codex-01/cdp-${mode}.out 2>&1 &
app_pid=$!
echo "xvfb=$xvfb_pid app=$app_pid"
for i in $(seq 1 20); do curl -s http://127.0.0.1:9222/json/version >/work/solve/attempt-codex-01/cdp-${mode}-version.json && break || sleep 1; done
curl -s http://127.0.0.1:9222/json/list > /work/solve/attempt-codex-01/cdp-${mode}-pages.json || true
xwininfo -root -tree > /work/solve/attempt-codex-01/cdp-${mode}-xwininfo.txt 2>&1 || true
xwd -root -silent | xwdtopnm 2>/tmp/xwd.err | pnmtopng > /work/solve/attempt-codex-01/cdp-${mode}-screen.png 2>/tmp/png.err || true
sleep 20
curl -s http://127.0.0.1:9222/json/list > /work/solve/attempt-codex-01/cdp-${mode}-pages-late.json || true
xwd -root -silent | xwdtopnm 2>/tmp/xwd2.err | pnmtopng > /work/solve/attempt-codex-01/cdp-${mode}-screen-late.png 2>/tmp/png2.err || true
kill "$app_pid" "$xvfb_pid" 2>/dev/null || true
wait "$app_pid" 2>/dev/null || true
wait "$xvfb_pid" 2>/dev/null || true
