#!/usr/bin/env bash
set -euo pipefail

ROOT="/Users/jeromequeck/CTF/competitions/nhnc-2026/challenges/legendyang/watch-tv"
ATTEMPT="$ROOT/solve/attempt-codex-05"
OUT="$ATTEMPT/runtime_deep_dump"
IMG="watchtv-local-runtime:attempt-codex-05"
CTR="watchtv-runtime-deep-$$"

rm -rf "$OUT"
mkdir -p "$OUT"

cleanup() {
  docker rm -f "$CTR" >/dev/null 2>&1 || true
}
trap cleanup EXIT

echo "[run] $CTR" | tee "$OUT/run.log"
docker run -d --platform linux/amd64 --name "$CTR" -p 127.0.0.1::6080 "$IMG" >>"$OUT/run.log"

for i in $(seq 1 90); do
  if [ "$(docker inspect -f '{{.State.Running}}' "$CTR" 2>/dev/null || echo false)" != "true" ]; then
    echo "[run] exited early" | tee -a "$OUT/run.log"
    break
  fi
  if docker logs "$CTR" 2>&1 | grep -q "TV-APP ready"; then
    sleep 3
    break
  fi
  sleep 1
done

docker logs "$CTR" >"$OUT/container.log" 2>&1 || true
docker inspect "$CTR" >"$OUT/container_inspect.json" 2>&1 || true
docker port "$CTR" 6080/tcp >"$OUT/port.txt" || true

docker exec "$CTR" bash -lc '
set -e
pid="$(pidof tv-app || true)"
echo "pid=$pid"
if [ -n "$pid" ]; then
  echo "=== cwd ==="; readlink -f "/proc/$pid/cwd" || true
  echo "=== exe ==="; readlink -f "/proc/$pid/exe" || true
  echo "=== cmdline ==="; tr "\0" " " < "/proc/$pid/cmdline"; echo
  echo "=== environ ==="; tr "\0" "\n" < "/proc/$pid/environ" | sort
  echo "=== fds ==="; ls -l "/proc/$pid/fd" || true
  echo "=== maps onefile/app/backend/qml ==="; grep -E "onefile|/app|backend|qml|config" "/proc/$pid/maps" || true
fi
' >"$OUT/process.txt" 2>&1 || true

docker exec "$CTR" bash -lc '
set -e
echo "=== /tmp roots ==="
find /tmp -maxdepth 2 -mindepth 1 -printf "%M %u:%g %s %p\n" | sort
echo "=== selected files ==="
find /tmp -maxdepth 8 -type f \( \
  -name "config.yaml" -o -name "config.yaml.example" -o -name "mpv.conf" -o -name "mpv.conf.example" -o \
  -name "yt_api.pl" -o -name "main.qml" -o -name "subscriptions.json" -o -name "current_instance.json" -o \
  -name "instances.json" -o -name "*.py" -o -name "*.qml" -o -name "*.pm" \
\) -printf "%M %u:%g %s %p\n" | sort
' >"$OUT/tmp_files.txt" 2>&1 || true

docker exec "$CTR" bash -lc '
set -e
one="$(find /tmp -maxdepth 1 -type d -name "onefile_*" | head -n 1)"
echo "onefile=$one"
if [ -n "$one" ]; then
  find "$one" -maxdepth 4 -type f -printf "%P\t%s\n" | sort | head -n 500
  echo "=== config example ==="
  sed -n "1,140p" "$one/config.yaml.example" 2>/dev/null || true
  echo "=== backend dir ==="
  find "$one/backend" -maxdepth 3 -type f -printf "%P\t%s\n" 2>/dev/null | sort || true
  echo "=== grep writable/config/source strings ==="
  grep -RInE "config.yaml|subscriptions|invidious|thumbnail|QUrl|Image|source|http://|https://" "$one/backend" "$one/ui" "$one/config.yaml.example" 2>/dev/null | head -n 260 || true
fi
' >"$OUT/onefile_detail.txt" 2>&1 || true

mkdir -p "$OUT/copied"
one_path="$(docker exec "$CTR" bash -lc 'find /tmp -maxdepth 1 -type d -name "onefile_*" | head -n 1' 2>/dev/null || true)"
if [ -n "$one_path" ]; then
  docker cp "$CTR:$one_path" "$OUT/copied/onefile" >/dev/null 2>&1 || true
fi

echo "[done]" | tee -a "$OUT/run.log"
