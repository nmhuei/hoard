#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-challenges.ringzer0ctf.com}"
PORT="${PORT:-10325}"
USER="${USER_NAME:-agent}"
PASS="${PASS:-agent}"

export SSHPASS="$PASS"

run_remote() {
  sshpass -e ssh \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o ConnectTimeout=10 \
    -o NumberOfPasswordPrompts=1 \
    -p "$PORT" "$USER@$HOST" "$@"
}

echo "=== direct help/no stdin ==="
run_remote '/home/agent/vault' </dev/null || true

echo "=== common password guesses ==="
for guess in agent vault password password.conf flag open sesame letmein ringzer0 TheVault; do
  printf '%s\n' "--- guess=$guess"
  printf '%s\n' "$guess" | run_remote '/home/agent/vault' || true
done

echo "=== try argv guesses ==="
for guess in agent vault password password.conf flag open sesame letmein ringzer0 TheVault; do
  printf '%s\n' "--- argv=$guess"
  run_remote "/home/agent/vault '$guess'" || true
done
