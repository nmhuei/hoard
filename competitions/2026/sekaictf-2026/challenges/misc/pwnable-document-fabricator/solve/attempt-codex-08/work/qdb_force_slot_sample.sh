#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 4 ]; then
  echo "usage: qdb_force_slot_sample.sh /work/input.emf static_target_hex field_off_hex /work/output.log" >&2
  exit 64
fi

INPUT="$1"
TARGET_STATIC="$2"
FIELD_OFF="$3"
LOG="$4"

NODE=/work/solve/attempt-codex-01/node24/node-v24.18.0-linux-x64/bin/node
CONVERT=/work/solve/attempt-codex-03/pwn-sidecar/qdb_convert03.js
PORT=$((37000 + (RANDOM % 1000)))
QOUT=/tmp/qdb-force-slot-qemu.out
GCMD=/tmp/qdb-force-slot.gdb

rm -f "$LOG" "$QOUT" "$GCMD" /tmp/qdb-force-slot.pdf
export LD_LIBRARY_PATH=/work/solve/attempt-codex-02/pdfnet-node:${LD_LIBRARY_PATH:-}
export NODE_PATH=/work/solve/attempt-codex-01/local-node/node_modules:${NODE_PATH:-}

(qemu-x86_64 -g "$PORT" "$NODE" --jitless "$CONVERT" "$INPUT" /tmp/qdb-force-slot.pdf >"$QOUT" 2>&1) &
QPID=$!
cleanup() {
  kill "$QPID" >/dev/null 2>&1 || true
  rm -f "$GCMD"
}
trap cleanup EXIT
sleep 0.45

MAP_LINE="$(awk '/libPDFNetC.so/ && /r.xp/ {print; exit}' "/proc/$QPID/maps" || true)"
MAP_START="$(printf '%s\n' "$MAP_LINE" | awk '{split($1,a,"-"); print a[1]}')"
MAP_OFF="$(printf '%s\n' "$MAP_LINE" | awk '{print $3}')"
if [ -n "${MAP_START:-}" ] && [ -n "${MAP_OFF:-}" ]; then
  BASE="$(printf '%x' $((0x$MAP_START - 0x$MAP_OFF)))"
else
  BASE="${QDB_PDFBASE:-4034800000}"
fi

TARGET_ABS="$(printf '0x%x' $((0x$BASE + TARGET_STATIC)))"
FORCED_SLOT="$(printf '0x%x' $((0x$BASE + TARGET_STATIC - FIELD_OFF)))"
SLOT_COMPUTED="$(printf '0x%x' $((0x$BASE + 0x1ba13df)))"
AFTER_SLOT_TYPE="$(printf '0x%x' $((0x$BASE + 0x1ba13e4)))"
AFTER_COLOR_COPY="$(printf '0x%x' $((0x$BASE + 0x1ba1449)))"
AFTER_FIRST_COW="$(printf '0x%x' $((0x$BASE + 0x1ba145b)))"
BEFORE_LATE="$(printf '0x%x' $((0x$BASE + 0x1ba1518)))"
AFTER_Q188="$(printf '0x%x' $((0x$BASE + 0x1ba15a5)))"
AFTER_Q190="$(printf '0x%x' $((0x$BASE + 0x1ba15b4)))"
AFTER_Q1A0="$(printf '0x%x' $((0x$BASE + 0x1ba15c3)))"

cat >"$GCMD" <<EOF
set pagination off
set confirm off
set disassembly-flavor intel
set \$target = (long*)$TARGET_ABS
set \$forced = (char*)$FORCED_SLOT
define dump_target
  printf "%s pc=%p slot=%p target=%p value=%p\\n", \$arg0, \$pc, \$rbx, \$target, *(void**)\$target
  x/8gx ((char*)\$target)-0x20
end
target remote :$PORT
break *$SLOT_COMPUTED
commands
  silent
  printf "ORIG_SLOT pc=%p orig=%p forced=%p target=%p field_off=0x%x\\n", \$pc, \$rbx, \$forced, \$target, $FIELD_OFF
  set \$rbx = (long)\$forced
  dump_target "SLOT_FORCED"
  continue
end
break *$AFTER_SLOT_TYPE
commands
  silent
  dump_target "AFTER_SLOT_TYPE"
  continue
end
break *$AFTER_COLOR_COPY
commands
  silent
  dump_target "AFTER_COLOR_COPY"
  continue
end
break *$AFTER_FIRST_COW
commands
  silent
  dump_target "AFTER_FIRST_COW"
  continue
end
break *$BEFORE_LATE
commands
  silent
  dump_target "BEFORE_LATE"
  continue
end
break *$AFTER_Q188
commands
  silent
  dump_target "AFTER_Q188"
  continue
end
break *$AFTER_Q190
commands
  silent
  dump_target "AFTER_Q190"
  continue
end
break *$AFTER_Q1A0
commands
  silent
  dump_target "AFTER_Q1A0"
  continue
end
continue
dump_target "STOP"
EOF

{
  printf 'qpid=%s map=%s\npdfbase=0x%s target_static=0x%x target_abs=%s forced_slot=%s field_off=0x%x input=%s\n' "$QPID" "$MAP_LINE" "$BASE" "$TARGET_STATIC" "$TARGET_ABS" "$FORCED_SLOT" "$FIELD_OFF" "$INPUT"
  gdb -nx -q -batch -x "$GCMD" "$NODE" || true
  printf '\n--- qemu output ---\n'
  cat "$QOUT" || true
} >"$LOG" 2>&1
