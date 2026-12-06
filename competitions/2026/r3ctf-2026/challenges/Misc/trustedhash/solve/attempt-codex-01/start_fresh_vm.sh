#!/usr/bin/env bash
set -euo pipefail

attempt=/Users/jeromequeck/CTF/competitions/r3ctf-2026/challenges/Misc/trustedhash/solve/attempt-codex-01
inst="$attempt/instance_fresh.json"

python3 - "$inst" "$attempt/fresh_ports.env" <<'PY'
import json, socket, sys, urllib.request
inst, out_path = sys.argv[1], sys.argv[2]
with open(inst) as f:
    data = json.load(f)
entries = []
for ep in data.get("exposed_ports", []):
    host, port_s = ep["address"].rsplit(":", 1)
    port = int(port_s)
    kind = "unknown"
    try:
        with socket.create_connection((host, port), timeout=2) as s:
            s.settimeout(2)
            try:
                b = s.recv(64)
            except socket.timeout:
                b = b""
        if b.startswith(b"SSH-"):
            kind = "ssh"
    except OSError:
        pass
    if kind == "unknown":
        try:
            with urllib.request.urlopen(f"http://{host}:{port}/api/state", timeout=3) as r:
                if r.status == 200:
                    kind = "web"
        except Exception:
            pass
    entries.append((kind, host, port, ep.get("name", "")))
web = next((e for e in entries if e[0] == "web"), None)
if not web:
    print(entries)
    raise SystemExit("could not identify web port")
with open(out_path, "w") as out:
    out.write(f"WEB_HOST={web[1]}\nWEB_PORT={web[2]}\n")
    out.write("SSH_HOST=\nSSH_PORT=\n")
print({"web": f"{web[1]}:{web[2]}", "all": entries})
PY

set -a
source "$attempt/fresh_ports.env"
set +a

curl -fsS -X POST "http://${WEB_HOST}:${WEB_PORT}/api/start" > "$attempt/start_vm_fresh.json"
curl -fsS "http://${WEB_HOST}:${WEB_PORT}/api/state" > "$attempt/state_fresh_after_start.json"

python3 - "$inst" "$attempt/fresh_ports.env" <<'PY'
import json, socket, sys, time
inst, env_path = sys.argv[1], sys.argv[2]
with open(inst) as f:
    data = json.load(f)
ports = []
for ep in data.get("exposed_ports", []):
    host, port_s = ep["address"].rsplit(":", 1)
    ports.append((host, int(port_s), ep.get("name", "")))
ssh = None
for _ in range(30):
    for host, port, name in ports:
        try:
            with socket.create_connection((host, port), timeout=2) as s:
                s.settimeout(2)
                b = s.recv(64)
            if b.startswith(b"SSH-"):
                ssh = (host, port, name)
                break
        except OSError:
            pass
    if ssh:
        break
    time.sleep(2)
if not ssh:
    raise SystemExit("ssh did not become ready")
lines = []
with open(env_path) as f:
    for line in f:
        if not line.startswith(("SSH_HOST=", "SSH_PORT=")):
            lines.append(line)
lines.append(f"SSH_HOST={ssh[0]}\n")
lines.append(f"SSH_PORT={ssh[1]}\n")
with open(env_path, "w") as f:
    f.writelines(lines)
print({"ssh": f"{ssh[0]}:{ssh[1]}", "name": ssh[2]})
PY

python3 - "$attempt/start_vm_fresh.json" "$attempt/state_fresh_after_start.json" <<'PY'
import json, sys
with open(sys.argv[1]) as f:
    start = json.load(f)
with open(sys.argv[2]) as f:
    state = json.load(f)
print({
    "start_keys": sorted(start.keys()),
    "phase": state.get("phase"),
    "vm": state.get("vm", {}).get("state"),
    "attester_last_ok": state.get("attester", {}).get("last_ok"),
})
PY
