#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "handshake_boundary_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-handshake"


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
        "run/signer_secret",
    ]:
        shutil.copy2(src / rel, RUNTIME / rel)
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
rm -f /work/solve/attempt-codex-06/handshake_boundary_probe/sock/whws.sock
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/handshake_boundary_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/handshake_boundary_probe/inner.stdout 2> /work/solve/attempt-codex-06/handshake_boundary_probe/inner.stderr &
echo $! > /work/solve/attempt-codex-06/handshake_boundary_probe/inner.pid
sleep 600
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


def write_perl_client():
    client = OUT / "raw_handshake_client.pl"
    client.write_text(
        r'''#!/usr/bin/env perl
use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $req_path = $ENV{"REQ_PATH"} // die "REQ_PATH missing\n";
open(my $fh, "<:raw", $req_path) or die "open req: $!\n";
local $/;
my $req = <$fh>;
close($fh);

my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
if (!$sock) {
  print "{\"kind\":\"connect_error\",\"value\":\"$!\"}\n";
  exit 2;
}
$sock->autoflush(1);
print $sock $req;
my $sel = IO::Select->new($sock);
my $buf = "";
for (1..10) {
  last unless $sel->can_read(0.25);
  my $chunk = "";
  my $r = sysread($sock, $chunk, 4096);
  last unless defined($r) && $r > 0;
  $buf .= $chunk;
}
$buf =~ s/\\/\\\\/g;
$buf =~ s/"/\\"/g;
$buf =~ s/\r/\\r/g;
$buf =~ s/\n/\\n/g;
print "{\"kind\":\"recv\",\"value\":\"$buf\"}\n";
close($sock);
''')
    return client


def req(key_line, extra="", prefix="GET /ws HTTP/1.1\r\n", suffix="\r\n"):
    return (
        prefix
        + "Host: whcms.local\r\n"
        + "Upgrade: websocket\r\n"
        + "Connection: Upgrade\r\n"
        + key_line
        + "Sec-WebSocket-Version: 13\r\n"
        + extra
        + suffix
    )


def probe(label, request_text):
    req_path = OUT / f"req_{label}.bin"
    req_path.write_bytes(request_text.encode("latin-1", "replace"))
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-06/handshake_boundary_probe/sock/whws.sock "
        f"REQ_PATH=/work/solve/attempt-codex-06/handshake_boundary_probe/{req_path.name} "
        "perl /work/solve/attempt-codex-06/handshake_boundary_probe/raw_handshake_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh], timeout=8)
    events = []
    for line in got.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except Exception:
            events.append({"kind": "raw", "value": line})
    ps = run(["docker", "exec", NAME, "/bin/bash", "-lc", "pgrep -a whws_inner || true"], timeout=5)
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events, "proc": ps.stdout.strip()}


def main():
    reset_runtime()
    write_perl_client()
    proc = None
    result = {"tests": []}
    valid = "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"
    cases = {
        "valid_baseline": req(valid),
        "missing_key": req(""),
        "empty_key": req("Sec-WebSocket-Key: \r\n"),
        "key_127_chars": req("Sec-WebSocket-Key: " + ("A" * 127) + "\r\n"),
        "key_128_chars": req("Sec-WebSocket-Key: " + ("A" * 128) + "\r\n"),
        "key_512_chars": req("Sec-WebSocket-Key: " + ("A" * 512) + "\r\n"),
        "duplicate_key_valid_then_long": req(valid + "Sec-WebSocket-Key: " + ("B" * 128) + "\r\n"),
        "duplicate_key_long_then_valid": req("Sec-WebSocket-Key: " + ("B" * 128) + "\r\n" + valid),
        "lowercase_key": req("sec-websocket-key: dGhlIHNhbXBsZSBub25jZQ==\r\n"),
        "space_before_colon": req("Sec-WebSocket-Key : dGhlIHNhbXBsZSBub25jZQ==\r\n"),
        "crlf_injected_second_key": req("Sec-WebSocket-Key: AAAA\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"),
        "huge_header_before_key": req(valid, extra=("X-Pad: " + ("P" * 7600) + "\r\n")),
        "huge_header_no_terminator": req(valid, suffix=""),
    }
    try:
        proc = start_container()
        for label, request_text in cases.items():
            result["tests"].append(probe(label, request_text))
        result["accepted"] = [
            t["label"]
            for t in result["tests"]
            if any("101 Switching Protocols" in ev.get("value", "") for ev in t["events"])
        ]
        result["crashish"] = [
            t["label"]
            for t in result["tests"]
            if t["returncode"] != 0 and "connect_error" not in json.dumps(t["events"])
        ]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {"test_count": len(result["tests"]), "accepted": result.get("accepted", []), "crashish": result.get("crashish", [])}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
