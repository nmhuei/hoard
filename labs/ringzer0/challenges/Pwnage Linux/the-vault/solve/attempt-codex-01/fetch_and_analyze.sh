#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-challenges.ringzer0ctf.com}"
PORT="${PORT:-10325}"
USER="${USER_NAME:-agent}"
PASS="${PASS:-agent}"
OUTDIR="$(cd "$(dirname "$0")" && pwd)"

export SSHPASS="$PASS"

sshpass -e scp \
  -P "$PORT" \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/dev/null \
  -o ConnectTimeout=10 \
  "$USER@$HOST:/home/agent/vault" "$OUTDIR/vault.bin"

chmod 0644 "$OUTDIR/vault.bin"

{
  echo "=== file ==="
  file "$OUTDIR/vault.bin"
  echo "=== checksec ==="
  checksec --file="$OUTDIR/vault.bin" 2>/dev/null || true
  echo "=== strings ==="
  strings -a -n 3 "$OUTDIR/vault.bin"
  echo "=== symbols ==="
  nm -an "$OUTDIR/vault.bin" 2>/dev/null || true
  echo "=== ldd ==="
  ldd "$OUTDIR/vault.bin" 2>/dev/null || true
  echo "=== objdump imports ==="
  objdump -T "$OUTDIR/vault.bin" 2>/dev/null || true
  echo "=== main disasm candidates ==="
  objdump -d -M intel "$OUTDIR/vault.bin" | sed -n '1,260p'
} | tee "$OUTDIR/vault_analysis.txt"
