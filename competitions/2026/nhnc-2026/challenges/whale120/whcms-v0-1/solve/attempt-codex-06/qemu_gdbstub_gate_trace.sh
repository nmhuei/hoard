#!/usr/bin/env bash
set -euo pipefail

OUT=/work/solve/attempt-codex-06/breakpoint_trace
SOCK="$OUT/whws.sock"
INNER=/tmp/codex06-bp-whws-inner
PUB=/work/solve/attempt-codex-03/docker_runtime_samples/run-0/config/uov_public.bin
PORT=31337

rm -rf "$OUT"
mkdir -p "$OUT" /app/uploads/whale /app/uploads/reader
cp /work/solve/attempt-codex-06/whws_inner.elf "$INNER"
chmod 755 "$INNER"
rm -f "$SOCK"

python3 - <<'PY' >"$OUT/tokens.env"
import json
from pathlib import Path
p = Path("/work/solve/attempt-codex-06/signed_separator_semantics/result.json")
j = json.loads(p.read_text())
tokens = {}
for case in j.get("cases", []):
    label = case.get("label")
    tok = case.get("signer", {}).get("json", {}).get("token")
    if label == "baseline_member" and tok:
        tokens["MEMBER_TOKEN"] = tok
    if label == "baseline_admin" and tok:
        tokens["ADMIN_TOKEN"] = tok
for k, v in tokens.items():
    print(f"{k}={v}")
PY
source "$OUT/tokens.env"

cat >"$OUT/gate_trace.gdb" <<'EOF'
set pagination off
set confirm off
set verbose off
set breakpoint pending on
set disassemble-next-line off
set follow-fork-mode child
set detach-on-fork off
target remote :31337
set $base = 0x555555554000
printf "ENTRY pc=0x%lx assumed_guest_pie_base=0x%lx\n", $pc, $base

b *($base+0x49a9)
commands
silent
printf "HIT process_flag_cmp pc=0x%lx rsp=0x%lx auth_flag=%d\n", $pc, $rsp, *(int*)($rsp+0x60)
printf "  username="
x/s $rsp+0x64
printf "  role="
x/s $rsp+0x84
continue
end

b *($base+0x49b4)
commands
silent
printf "HIT process_role_cmp_setup pc=0x%lx auth_flag=%d role=", $pc, *(int*)($rsp+0x60)
x/s $rsp+0x84
continue
end

b *($base+0x49ce)
commands
silent
printf "HIT process_user_cmp_setup pc=0x%lx auth_flag=%d username=", $pc, *(int*)($rsp+0x60)
x/s $rsp+0x64
continue
end

b *($base+0x4b13)
commands
silent
printf "HIT not_allowed_send pc=0x%lx auth_flag=%d username=", $pc, *(int*)($rsp+0x60)
x/s $rsp+0x64
printf "  role="
x/s $rsp+0x84
continue
end

b *($base+0x5b19)
commands
silent
printf "HIT auth_success_flag_write pc=0x%lx before_flag=%d parsed_user_ptr=", $pc, *(int*)($rsp+0x60)
x/s $rbp
printf "  parsed_role_ptr="
x/s $r12
continue
end

continue
EOF

PUBLIC_KEY_PATH="$PUB" WS_SOCKET_PATH="$SOCK" qemu-x86_64 -g "$PORT" "$INNER" \
  >"$OUT/whws.stdout" 2>"$OUT/whws.stderr" &
qpid=$!
echo "$qpid" >"$OUT/qemu.pid"

gdb -nx -nh -q "$INNER" -x "$OUT/gate_trace.gdb" >"$OUT/gate_trace.log" 2>&1 &
gpid=$!
echo "$gpid" >"$OUT/gdb.pid"

for _ in $(seq 1 120); do
  if [[ -S "$SOCK" ]]; then
    break
  fi
  if ! kill -0 "$qpid" 2>/dev/null; then
    echo "qemu exited before socket" >"$OUT/early_exit.txt"
    break
  fi
  sleep 0.1
done

if [[ -S "$SOCK" ]]; then
  python3 /work/solve/attempt-codex-06/qemu_gdbstub_gate_trace_client.py \
    --sock "$SOCK" \
    --member-token "$MEMBER_TOKEN" \
    --admin-token "$ADMIN_TOKEN" \
    --out "$OUT/client_events.jsonl" || true
else
  echo "socket_not_ready" >"$OUT/client_events.jsonl"
fi

sleep 1
kill "$qpid" "$gpid" 2>/dev/null || true
wait "$qpid" 2>/dev/null || true
wait "$gpid" 2>/dev/null || true

python3 /work/solve/attempt-codex-06/summarize_qemu_gdbstub_gate_trace.py
