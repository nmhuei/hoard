#!/usr/bin/env bash
set -euo pipefail

OUT=/work/solve/attempt-codex-06/qemu_syscall_trace_probe
SOCK="$OUT/whws.sock"
INNER=/tmp/codex06-trace-whws-inner
PUB=/work/solve/attempt-codex-03/docker_runtime_samples/run-0/config/uov_public.bin

rm -rf "$OUT"
mkdir -p "$OUT" /app/uploads/whale /app/uploads/reader
cp /work/solve/attempt-codex-06/whws_inner.elf "$INNER"
chmod 755 "$INNER"
rm -f "$SOCK"

PUBLIC_KEY_PATH="$PUB" WS_SOCKET_PATH="$SOCK" timeout 8s qemu-x86_64 -strace "$INNER" \
  >"$OUT/whws.stdout" 2>"$OUT/qemu_strace.log" &
pid=$!
echo "$pid" > "$OUT/qemu.pid"

for _ in $(seq 1 80); do
  if [[ -S "$SOCK" ]]; then
    break
  fi
  if ! kill -0 "$pid" 2>/dev/null; then
    echo "qemu whws exited before socket" > "$OUT/early_exit.txt"
    python3 /work/solve/attempt-codex-06/summarize_qemu_syscall_trace.py
    exit 0
  fi
  sleep 0.1
done

cat > "$OUT/frames_unauth_process.jsonl" <<'EOF'
{"type":"process","name":"trace;printf TRACEHIT>&4;.png"}
EOF
cat > "$OUT/frames_bad_auth_then_process.jsonl" <<'EOF'
{"type":"auth","token":"not-a-token"}
{"type":"process","name":"trace;printf TRACEHIT>&4;.png"}
EOF
cat > "$OUT/frames_message_and_process.jsonl" <<'EOF'
{"type":"message","text":"trace-probe"}
{"type":"process","name":"trace;printf TRACEHIT>&4;.png"}
EOF

for f in "$OUT"/frames_*.jsonl; do
  base=$(basename "$f" .jsonl)
  SOCK_PATH="$SOCK" FRAMES_JSONL="$f" python3 - <<'PY' >"$OUT/${base}.client.jsonl" 2>"$OUT/${base}.client.stderr" || true
import json
import os
import socket
import struct
import time

sock_path = os.environ["SOCK_PATH"]
frames_path = os.environ["FRAMES_JSONL"]

def emit(kind, value):
    print(json.dumps({"kind": kind, "value": value}, ensure_ascii=False), flush=True)

def recv_exact(sock, n):
    data = b""
    while len(data) < n:
        chunk = sock.recv(n - len(data))
        if not chunk:
            return None
        data += chunk
    return data

def recv_frame(sock, timeout=0.8):
    sock.settimeout(timeout)
    try:
        h = recv_exact(sock, 2)
    except TimeoutError:
        return None
    if not h:
        return None
    b1, b2 = h
    ln = b2 & 0x7f
    if ln == 126:
        ext = recv_exact(sock, 2)
        if not ext:
            return None
        ln = struct.unpack(">H", ext)[0]
    elif ln == 127:
        ext = recv_exact(sock, 8)
        if not ext:
            return None
        ln = struct.unpack(">Q", ext)[0]
    if b2 & 0x80:
        mask = recv_exact(sock, 4)
    else:
        mask = b""
    payload = recv_exact(sock, ln) or b""
    if mask:
        payload = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    return payload.decode("utf-8", "replace")

def send_text(sock, text):
    data = text.encode()
    mask = b"QEMU"
    if len(data) < 126:
        hdr = bytes([0x81, 0x80 | len(data)])
    else:
        hdr = bytes([0x81, 0x80 | 126]) + struct.pack(">H", len(data))
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    sock.sendall(hdr + mask + masked)

s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.connect(sock_path)
s.sendall(
    b"GET /ws HTTP/1.1\r\n"
    b"Host: whcms.local\r\n"
    b"Upgrade: websocket\r\n"
    b"Connection: Upgrade\r\n"
    b"Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"
    b"Sec-WebSocket-Version: 13\r\n\r\n"
)
buf = b""
while b"\r\n\r\n" not in buf:
    buf += s.recv(1024)
emit("handshake", buf.decode("utf-8", "replace"))
r = recv_frame(s, 0.5)
if r is not None:
    emit("recv", r)
for line in open(frames_path, encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    emit("send", line)
    send_text(s, line)
    while True:
        r = recv_frame(s, 0.4)
        if r is None:
            break
        emit("recv", r)
s.close()
time.sleep(0.1)
PY
done

sleep 0.5
kill "$pid" 2>/dev/null || true
wait "$pid" 2>/dev/null || true
python3 /work/solve/attempt-codex-06/summarize_qemu_syscall_trace.py
