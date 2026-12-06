#!/usr/bin/env bash
set -euo pipefail
host="$1"; port="$2"
apt-get update >/tmp/apt-update.log
apt-get install -y --no-install-recommends xvfb curl python3-websocket libgtk-3-0 libnss3 libasound2 libatk-bridge2.0-0 libxss1 libgbm1 >/tmp/apt-cdp-dom-deps.log
cd /work
export DISPLAY=:98
Xvfb :98 -screen 0 1280x800x24 >/work/solve/attempt-codex-01/xvfb-dom.log 2>&1 & xvfb_pid=$!
app_pid=""
trap 'kill "${app_pid:-}" "${xvfb_pid:-}" 2>/dev/null || true' EXIT
sleep 1
export R3CHAT_HOST="$host" R3CHAT_PORT="$port" R3CHAT_BOT=1 ELECTRON_DISABLE_SANDBOX=1
export XDG_CONFIG_HOME=/work/solve/attempt-codex-01/electron-dom-home/config XDG_CACHE_HOME=/work/solve/attempt-codex-01/electron-dom-home/cache
mkdir -p /work/solve/attempt-codex-01/electron-dom-home
/work/solve/attempt-codex-01/deb-root/opt/R3Chat/r3chat-client --no-sandbox --disable-gpu --remote-debugging-port=9222 --remote-allow-origins=* >/work/solve/attempt-codex-01/dom-bot.out 2>&1 & app_pid=$!
for i in $(seq 1 30); do curl -s http://127.0.0.1:9222/json/list >/dev/null && break || sleep 1; done
sleep 8
python3 solve/attempt-codex-01/cdp_eval_probe.py "(() => { const els=[...document.querySelectorAll('*')]; return {title:document.title, text:document.body.innerText, html:document.body.innerHTML.slice(0,8000), imgs:[...document.images].map(i=>({src:i.src,alt:i.alt,w:i.width,h:i.height,outer:i.outerHTML})), links:[...document.querySelectorAll('a')].map(a=>({href:a.href,text:a.innerText,outer:a.outerHTML})), webviews:[...document.querySelectorAll('webview')].map(w=>({src:w.src, outer:w.outerHTML}))}; })()" > /work/solve/attempt-codex-01/dom-eval.json
kill "$app_pid" "$xvfb_pid" 2>/dev/null || true
