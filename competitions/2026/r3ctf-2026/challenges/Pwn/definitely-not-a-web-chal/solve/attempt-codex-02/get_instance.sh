#!/usr/bin/env bash
set -euo pipefail

ROOT="/Users/jeromequeck/CTF/competitions/r3ctf-2026"
ATTEMPT="$ROOT/challenges/Pwn/definitely-not-a-web-chal/solve/attempt-codex-02"

cd "$ROOT"
set -a
. ./.env
set +a

base="https://ctf2026.r3kapig.com"
bearer=(-H "Authorization: Bearer ${R3CTF_TOKEN}")
basic=(-u "${R3CTF_USERNAME}:${R3CTF_PASSWORD}")

if ! curl -fsS -X POST "${bearer[@]}" "$base/api/game/1/challenge/14/instance" >"$ATTEMPT/instance_post.json"; then
    curl -fsS -X POST "${basic[@]}" "$base/api/game/1/challenge/14/instance" >"$ATTEMPT/instance_post.json" || true
fi
if ! curl -fsS "${bearer[@]}" "$base/api/game/1/instance" >"$ATTEMPT/instances.json"; then
    curl -fsS "${basic[@]}" "$base/api/game/1/instance" >"$ATTEMPT/instances.json"
fi

python3 "$ATTEMPT/parse_instance.py" "$ATTEMPT/instances.json" | tee "$ATTEMPT/target_url.txt"
