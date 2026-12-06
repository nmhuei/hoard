#!/usr/bin/env bash
set -euo pipefail

ROOT="/Users/jeromequeck/CTF/competitions/nhnc-2026/challenges/legendyang/watch-tv"
ATTEMPT="$ROOT/solve/attempt-codex-05"
OUT="$ATTEMPT/local_runtime_state_probe"
EXTRACT="$OUT/extracted"
IMG="watchtv-local-runtime:attempt-codex-05"
CTR="watchtv-local-runtime-$$"

rm -rf "$OUT"
mkdir -p "$EXTRACT"

python3 - <<'PY'
import zipfile
from pathlib import Path
root = Path("/Users/jeromequeck/CTF/competitions/nhnc-2026/challenges/legendyang/watch-tv")
out = root / "solve/attempt-codex-05/local_runtime_state_probe/extracted"
with zipfile.ZipFile(root / "handout/watchingtv_binonly.zip") as zf:
    zf.extractall(out)
PY
chmod +x "$EXTRACT/watchingtv_binonly/tv-app/dist/tv-app"
chmod +x "$EXTRACT/watchingtv_binonly/tv-app/start.sh"
python3 - <<'PY'
from pathlib import Path
dockerfile = Path("/Users/jeromequeck/CTF/competitions/nhnc-2026/challenges/legendyang/watch-tv/solve/attempt-codex-05/local_runtime_state_probe/extracted/watchingtv_binonly/tv-app/Dockerfile")
text = dockerfile.read_text()
text = text.replace("RUN chmod +x /app/start.sh", "RUN chmod +x /app/start.sh /app/tv-app")
dockerfile.write_text(text)
PY

echo "[build] $IMG" | tee "$OUT/probe.log"
/Users/jeromequeck/CTF/sandbox/box --build "$EXTRACT/watchingtv_binonly/tv-app" -t "$IMG" >>"$OUT/probe.log" 2>&1

cleanup() {
  docker rm -f "$CTR" >/dev/null 2>&1 || true
}
trap cleanup EXIT

echo "[run] $CTR" | tee -a "$OUT/probe.log"
docker run -d --platform linux/amd64 --name "$CTR" -p 127.0.0.1::6080 "$IMG" >>"$OUT/probe.log"

for i in $(seq 1 60); do
  if [ "$(docker inspect -f '{{.State.Running}}' "$CTR" 2>/dev/null || echo false)" != "true" ]; then
    echo "[run] container exited before readiness" | tee -a "$OUT/probe.log"
    break
  fi
  if docker logs "$CTR" 2>&1 | grep -q "TV-APP ready"; then
    break
  fi
  sleep 1
done

docker logs "$CTR" >"$OUT/container.log" 2>&1 || true
docker inspect "$CTR" >"$OUT/container_inspect.json" 2>&1 || true
docker port "$CTR" 6080/tcp >"$OUT/port.txt" || true

echo "[state-before]" | tee -a "$OUT/probe.log"
docker exec "$CTR" bash -lc '
set -x
pwd
ps auxww
find /app -maxdepth 3 -type f -printf "%p %s\n" | sort
find /tmp -maxdepth 4 \( -name config.yaml -o -name config.yaml.example -o -name mpv.conf -o -name mpv.conf.example -o -name subscriptions.json -o -name main.qml -o -name yt_api.pl \) -printf "%p %s\n" | sort
find /root -maxdepth 5 -type f -printf "%p %s\n" | sort 2>/dev/null || true
' >"$OUT/state_before.txt" 2>&1 || true

echo "[inject-user-action-model]" | tee -a "$OUT/probe.log"
docker exec "$CTR" bash -lc '
set -e
python3 - <<PY
from pathlib import Path
targets = [
    Path("/app/config.yaml"),
    Path("/tmp/tv-app-extract/config.yaml"),
    Path("/root/.config/tv-app/config.yaml"),
]
for p in targets:
    print("exists", p, p.exists(), "size", p.stat().st_size if p.exists() else "-")
    if p.exists():
        print(p.read_text(errors="replace")[:1000])
PY
' >"$OUT/config_locations.txt" 2>&1 || true

# Create a subscription-like JSON in the observed likely state locations and restart only the app
# process to see whether it treats subscription state as data only or can affect config.
docker exec "$CTR" bash -lc '
set -e
for d in /app /tmp/tv-app-extract /root /root/.config /root/.local/share /root/.local/share/tv-app; do
  mkdir -p "$d" 2>/dev/null || true
done
for f in /app/subscriptions.json /tmp/tv-app-extract/subscriptions.json /root/subscriptions.json /root/.config/subscriptions.json /root/.local/share/tv-app/subscriptions.json; do
  printf "%s\n" "[{\"id\":\"http://example.invalid/channel/chal%3A8080%2Fhitme\",\"name\":\"probe\"}]" > "$f" 2>/dev/null || true
done
find /app /tmp/tv-app-extract /root -maxdepth 4 -name subscriptions.json -printf "%p %s\n" 2>/dev/null | sort
' >"$OUT/subscription_seed.txt" 2>&1 || true

docker exec "$CTR" bash -lc '
set -x
find /app /tmp /root -maxdepth 5 \( -name config.yaml -o -name subscriptions.json -o -name current_instance.json -o -name instances.json \) -printf "%p %s\n" -exec sh -c "echo === {}; sed -n 1,80p {}" \; 2>/dev/null | sort
' >"$OUT/state_after_seed.txt" 2>&1 || true

echo "[done]" | tee -a "$OUT/probe.log"
cat "$OUT/probe.log"
