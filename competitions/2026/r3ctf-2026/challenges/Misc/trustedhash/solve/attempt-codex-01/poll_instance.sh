#!/usr/bin/env bash
set -euo pipefail
cd /Users/jeromequeck/CTF
set -a; source competitions/r3ctf-2026/.env; set +a
base=https://ctf2026.r3kapig.com
for i in $(seq 1 24); do
  curl -fsS -H "Authorization: Bearer ${R3CTF_TOKEN}" "$base/api/game/1/instance" > /tmp/trustedhash_instances.json
  python3 - <<'PY'
import json
with open('/tmp/trustedhash_instances.json') as f: data=json.load(f)
for x in data:
    if x.get('challenge_id')==17:
        print(json.dumps(x, indent=2))
        raise SystemExit(0 if x.get('state')=='Running' else 2)
print('no instance')
raise SystemExit(3)
PY
  rc=$?
  if [ "$rc" = 0 ]; then exit 0; fi
  sleep 5
done
exit 124
