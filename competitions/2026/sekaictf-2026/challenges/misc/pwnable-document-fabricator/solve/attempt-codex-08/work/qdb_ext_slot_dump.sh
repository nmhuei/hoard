#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "usage: qdb_ext_slot_dump.sh /work/input.emf /work/output.log" >&2
  exit 64
fi

INPUT="$1"
LOG="$2"

NODE=/work/solve/attempt-codex-01/node24/node-v24.18.0-linux-x64/bin/node
CONVERT=/work/solve/attempt-codex-03/pwn-sidecar/qdb_convert03.js
PORT=$((39000 + (RANDOM % 1000)))
QOUT=/tmp/qdb-ext-slot-qemu.out
GCMD=/tmp/qdb-ext-slot.gdb

rm -f "$LOG" "$QOUT" "$GCMD" /tmp/qdb-ext-slot.pdf
export LD_LIBRARY_PATH=/work/solve/attempt-codex-02/pdfnet-node:${LD_LIBRARY_PATH:-}
export NODE_PATH=/work/solve/attempt-codex-01/local-node/node_modules:${NODE_PATH:-}

(qemu-x86_64 -g "$PORT" "$NODE" --jitless "$CONVERT" "$INPUT" /tmp/qdb-ext-slot.pdf >"$QOUT" 2>&1) &
QPID=$!
cleanup() {
  kill "$QPID" >/dev/null 2>&1 || true
  rm -f "$GCMD"
}
trap cleanup EXIT
sleep 0.45

BASE="${QDB_PDFBASE:-4034800000}"
SLOT_COMPUTED="$(printf '0x%x' $((0x$BASE + 0x1ba1b32)))"
AFTER_Q1A0="$(printf '0x%x' $((0x$BASE + 0x1ba1d1f)))"

cat >"$GCMD" <<EOF
set pagination off
set confirm off
set disassembly-flavor intel
set \$slot = 0
target remote :$PORT
break *$SLOT_COMPUTED
commands
  silent
  set \$slot = \$rbx
  printf "EXT_SLOT slot=%p table=%p\\n", \$slot, \$slot - (16*0x1a8)
  continue
end
break *$AFTER_Q1A0
commands
  silent
  printf "EXT_AFTER_Q1A0 slot=%p\\n", \$slot
  x/54gx \$slot
  detach
  quit
end
continue
printf "STOP pc=%p slot=%p\\n", \$pc, \$slot
if \$slot != 0
  x/54gx \$slot
end
EOF

{
  printf 'qpid=%s pdfbase=0x%s input=%s\n' "$QPID" "$BASE" "$INPUT"
  gdb -nx -q -batch -x "$GCMD" "$NODE" || true
  printf '\n--- qemu output ---\n'
  cat "$QOUT" || true
} >"$LOG" 2>&1
