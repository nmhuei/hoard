#!/usr/bin/env bash
set -euo pipefail

attempt=/Users/jeromequeck/CTF/competitions/r3ctf-2026/challenges/Misc/trustedhash/solve/attempt-codex-01
cd /Users/jeromequeck/CTF
set -a
source competitions/r3ctf-2026/.env
set +a

base=https://ctf2026.r3kapig.com
challenge_id=17

curl -fsS -X DELETE -H "Authorization: Bearer ${R3CTF_TOKEN}" \
  "$base/api/game/1/challenge/${challenge_id}/instance" \
  > "$attempt/fresh_delete.json" || true

curl -fsS -X POST -H "Authorization: Bearer ${R3CTF_TOKEN}" \
  "$base/api/game/1/challenge/${challenge_id}/instance" \
  > "$attempt/fresh_create.json" || true

for _ in $(seq 1 60); do
  curl -fsS -H "Authorization: Bearer ${R3CTF_TOKEN}" \
    "$base/api/game/1/instance" > "$attempt/fresh_instances_all.json"
  if python3 - "$attempt/fresh_instances_all.json" "$attempt/instance_fresh.json" <<'PY'
import json, sys
src, dst = sys.argv[1], sys.argv[2]
with open(src) as f:
    data = json.load(f)
for item in data:
    if item.get("challenge_id") == 17:
        with open(dst, "w") as out:
            json.dump(item, out, indent=2)
            out.write("\n")
        print(json.dumps({
            "state": item.get("state"),
            "name": item.get("name"),
            "ports": item.get("exposed_ports", []),
        }, indent=2))
        raise SystemExit(0 if item.get("state") == "Running" else 2)
print("no trustedhash instance found")
raise SystemExit(3)
PY
  then
    exit 0
  fi
  sleep 5
done
exit 124
