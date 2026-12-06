#!/usr/bin/env python3
import json
import os
from pathlib import Path
import random
import shutil
import struct
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "raw_frame_mutation_fuzzer"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-raw-fuzz"
SEED = 0xC0D0606


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def reset_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    src = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in [
        "data/whcms.sqlite",
        "data/admin-note.txt",
        "config/uov_meta.json",
        "config/uov_public.bin",
        "logs/uov-selftest.log",
        "run/uov_private.json",
    ]:
        shutil.copy2(src / rel, RUNTIME / rel)
    # Signer secret is only for creating a local member baseline; no remote assumption.
    shutil.copy2(src / "run/signer_secret", RUNTIME / "run/signer_secret")
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-06/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/signer.stdout 2> /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/inner.stdout 2> /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/inner.stderr &
echo $! > /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/inner.pid
sleep 900
""".strip()
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash", IMAGE, "-lc", sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("container exited before socket")
        if SOCK.exists():
            return proc
        time.sleep(0.2)
    raise RuntimeError("socket not ready")


def write_raw_client():
    client = OUT / "raw_frame_client.pl"
    client.write_text(
        r'''#!/usr/bin/env perl
use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

sub hx { unpack("H*", $_[0] // "") }
my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $frames_path = $ENV{"FRAMES_HEX"} // die "FRAMES_HEX missing\n";
my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
if (!$sock) { print "{\"kind\":\"connect_error\",\"value\":\"$!\"}\n"; exit 2; }
$sock->autoflush(1);
print $sock "GET /ws HTTP/1.1\r\nHost: whcms.local\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n";
my $sel = IO::Select->new($sock);
my $buf = "";
while ($buf !~ /\r\n\r\n/s) {
  my $chunk = "";
  my $r = sysread($sock, $chunk, 4096);
  last unless defined($r) && $r > 0;
  $buf .= $chunk;
}
print "{\"kind\":\"handshake\",\"hex\":\"".hx($buf)."\"}\n";
if ($sel->can_read(0.2)) {
  my $chunk = "";
  sysread($sock, $chunk, 4096);
  print "{\"kind\":\"initial\",\"hex\":\"".hx($chunk)."\"}\n";
}
open(my $fh, "<", $frames_path) or die "open frames: $!\n";
while (my $line = <$fh>) {
  chomp $line; next if $line eq "";
  my $raw = pack("H*", $line);
  print $sock $raw;
  print "{\"kind\":\"sent\",\"hex\":\"$line\"}\n";
  for (1..3) {
    last unless $sel->can_read(0.2);
    my $chunk = "";
    my $r = sysread($sock, $chunk, 4096);
    last unless defined($r) && $r > 0;
    print "{\"kind\":\"recv\",\"hex\":\"".hx($chunk)."\"}\n";
  }
}
close($fh);
close($sock);
''')
    return client


def frame(payload=b"{}", opcode=1, fin=True, masked=True, length_mode=None, mask=b"Codx"):
    b1 = (0x80 if fin else 0) | (opcode & 0x0F)
    n = len(payload)
    mbit = 0x80 if masked else 0
    if length_mode == "126" or (length_mode is None and 126 <= n < 65536):
        hdr = bytes([b1, mbit | 126]) + struct.pack(">H", n)
    elif length_mode == "127":
        hdr = bytes([b1, mbit | 127]) + struct.pack(">Q", n)
    else:
        hdr = bytes([b1, mbit | n])
    if not masked:
        return hdr + payload
    mask = mask[:4].ljust(4, b"\0")
    enc = bytes(c ^ mask[i % 4] for i, c in enumerate(payload))
    return hdr + mask + enc


def signer_token():
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": "reader", "role": "member"}, separators=(",", ":")).encode()
    req = (
        b"POST /sign-token HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nContent-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode()
        + f"x-whcms-internal: {secret}\r\n".encode()
        + b"Connection: close\r\n\r\n"
        + body
    )
    sh = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    for _ in range(30):
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
        raw = got.stdout.decode("utf-8", "replace")
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            return json.loads(raw.partition("\r\n\r\n")[2])["token"]
        time.sleep(0.2)
    raise RuntimeError("signer did not respond")


def run_case(label, frames):
    path = OUT / f"frames_{label}.hex"
    path.write_text("\n".join(f.hex() for f in frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/sock/whws.sock "
        f"FRAMES_HEX=/work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/{path.name} "
        "perl /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/raw_frame_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh], timeout=10)
    events = []
    for line in got.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except Exception:
            events.append({"kind": "raw", "value": line})
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events}


def main():
    reset_runtime()
    write_raw_client()
    rng = random.Random(SEED)
    proc = None
    result = {"seed": SEED, "tests": []}
    try:
        proc = start_container()
        member_token = signer_token()
        auth_payload = json.dumps({"type": "auth", "token": member_token}, separators=(",", ":")).encode()
        proc_payload = b'{"type":"process","name":"seed;printf RAWFUZZ>&4;.png"}'
        fixed = {
            "unmasked_process": [frame(proc_payload, masked=False)],
            "continuation_process": [frame(proc_payload, opcode=0)],
            "binary_process": [frame(proc_payload, opcode=2)],
            "ping_process_payload": [frame(proc_payload, opcode=9)],
            "close_with_json": [frame(proc_payload, opcode=8)],
            "len127_small_process": [frame(proc_payload, length_mode="127")],
            "auth_member_then_len127_process": [frame(auth_payload), frame(proc_payload, length_mode="127")],
            "auth_member_then_unmasked_process": [frame(auth_payload), frame(proc_payload, masked=False)],
            "partial_fragment_auth_then_process": [
                frame(auth_payload[:12], fin=False, opcode=1),
                frame(auth_payload[12:], fin=True, opcode=0),
                frame(proc_payload),
            ],
        }
        for label, frames in fixed.items():
            result["tests"].append(run_case(label, frames))
        for i in range(80):
            payload = rng.choice([b"", b"{}", proc_payload, os.urandom(rng.choice([1, 2, 7, 31, 125, 126, 255]))])
            frames = [
                frame(
                    payload,
                    opcode=rng.randrange(16),
                    fin=rng.choice([True, False]),
                    masked=rng.choice([True, True, False]),
                    length_mode=rng.choice([None, None, "126", "127"]),
                    mask=os.urandom(4),
                )
            ]
            result["tests"].append(run_case(f"rand_{i:03d}", frames))
        stderr = (OUT / "inner.stderr").read_text(errors="replace") if (OUT / "inner.stderr").exists() else ""
        result["inner_stderr_tail"] = stderr[-4000:]
        result["interesting"] = [
            t["label"]
            for t in result["tests"]
            if t["returncode"] != 0 or any(ev.get("kind") == "recv" and "process" in ev.get("hex", "") for ev in t["events"])
        ]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "seed": SEED,
        "test_count": len(result["tests"]),
        "interesting": result.get("interesting", [])[:40],
        "inner_stderr_tail": result.get("inner_stderr_tail", "")[-1000:],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
