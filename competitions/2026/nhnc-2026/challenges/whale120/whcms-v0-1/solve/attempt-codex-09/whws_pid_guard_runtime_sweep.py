#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_pid_guard_runtime_sweep"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
NAME = f"whcms-codex09-pidsweep-{os.getpid()}"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=docker_env(),
        **kwargs,
    )


def rel(path: Path) -> str:
    return str(path.relative_to(CHAL))


def write_loop_client() -> None:
    (OUT / "loop_client.pl").write_text(
        r'''use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $n = int($ENV{"N"} // 500);
my @frames = (
  '{"type":"message","text":"pid-sweep"}',
  '{"type":"process","name":"pidseed"}',
  '{"type":"debug","cmd":"/readflag"}',
  '{"note":"aaa "type":"process","name":"pidseed"}',
);

sub esc {
    my ($s) = @_;
    $s = "" unless defined $s;
    $s =~ s/\\/\\\\/g;
    $s =~ s/"/\\"/g;
    $s =~ s/\r/\\r/g;
    $s =~ s/\n/\\n/g;
    $s =~ s/\t/\\t/g;
    $s =~ s/([[:cntrl:]])/sprintf("\\u%04x", ord($1))/eg;
    return $s;
}

sub read_exact {
    my ($sock, $n) = @_;
    my $buf = "";
    while (length($buf) < $n) {
        my $chunk = "";
        my $r = sysread($sock, $chunk, $n - length($buf));
        return undef unless defined($r) && $r > 0;
        $buf .= $chunk;
    }
    return $buf;
}

sub recv_frame {
    my ($sock, $timeout) = @_;
    my $sel = IO::Select->new($sock);
    return undef unless $sel->can_read($timeout);
    my $h = read_exact($sock, 2);
    return undef unless defined $h;
    my ($b1, $b2) = unpack("CC", $h);
    my $len = $b2 & 0x7f;
    if ($len == 126) {
        my $x = read_exact($sock, 2);
        return undef unless defined $x;
        $len = unpack("n", $x);
    } elsif ($len == 127) {
        my $x = read_exact($sock, 8);
        return undef unless defined $x;
        my @v = unpack("NN", $x);
        $len = $v[1];
    }
    my $mask = "";
    if ($b2 & 0x80) {
        $mask = read_exact($sock, 4);
        return undef unless defined $mask;
    }
    my $data = read_exact($sock, $len);
    return undef unless defined $data;
    if (length($mask) == 4) {
        my @m = unpack("C4", $mask);
        my @d = unpack("C*", $data);
        for my $i (0..$#d) {
            $d[$i] ^= $m[$i % 4];
        }
        $data = pack("C*", @d);
    }
    return $data;
}

sub send_frame {
    my ($sock, $text) = @_;
    my $len = length($text);
    my $mask = "Codx";
    my $hdr;
    if ($len < 126) {
        $hdr = pack("CC", 0x81, 0x80 | $len);
    } else {
        $hdr = pack("CCn", 0x81, 0x80 | 126, $len);
    }
    my @m = unpack("C4", $mask);
    my @d = unpack("C*", $text);
    for my $i (0..$#d) {
        $d[$i] ^= $m[$i % 4];
    }
    print $sock $hdr . $mask . pack("C*", @d);
}

sub run_once {
    my ($idx) = @_;
    my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
    if (!$sock) {
        print "{\"i\":$idx,\"error\":\"" . esc("$!") . "\"}\n";
        return;
    }
    $sock->autoflush(1);
    my $req = "GET /ws HTTP/1.1\r\n"
        . "Host: whcms.local\r\n"
        . "Upgrade: websocket\r\n"
        . "Connection: Upgrade\r\n"
        . "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"
        . "Sec-WebSocket-Version: 13\r\n\r\n";
    print $sock $req;
    my $hs = "";
    while ($hs !~ /\r\n\r\n/s) {
        my $chunk = "";
        my $r = sysread($sock, $chunk, 1024);
        last unless defined($r) && $r > 0;
        $hs .= $chunk;
    }
    my @recv = ();
    my $first = recv_frame($sock, 0.25);
    push @recv, $first if defined $first;
    for my $f (@frames) {
        send_frame($sock, $f);
        my $r = recv_frame($sock, 0.25);
        push @recv, $r if defined $r;
    }
    close($sock);
    print "{\"i\":$idx,\"recv\":[";
    for my $j (0..$#recv) {
        print "," if $j;
        print "\"" . esc($recv[$j]) . "\"";
    }
    print "]}\n";
}

for (my $i = 0; $i < $n; $i++) {
    run_once($i);
}
''',
        encoding="utf-8",
    )


def reset_runtime() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "uploads/whale"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_RUNTIME / "config" / "uov_public.bin", RUNTIME / "config" / "uov_public.bin")
    write_loop_client()


def start_container() -> subprocess.Popen[bytes]:
    run(["docker", "rm", "-f", NAME], timeout=20)
    sh = f"""
set -euo pipefail
cp /work/{rel(INNER)} /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/{rel(SOCK)}
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export UPLOAD_DIR=/app/uploads
export WS_SOCKET_PATH=/work/{rel(SOCK)}
gosu whcms /tmp/whws_inner > /work/{rel(OUT / 'inner.stdout')} 2> /work/{rel(OUT / 'inner.stderr')} &
sleep 300
""".strip()
    cmd = [
        "docker",
        "run",
        "--name",
        NAME,
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{RUNTIME / 'config'}:/app/config",
        "-v",
        f"{RUNTIME / 'uploads'}:/app/uploads",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(
        cmd,
        stdout=(OUT / "docker.stdout").open("wb"),
        stderr=(OUT / "docker.stderr").open("wb"),
        env=docker_env(),
    )
    deadline = time.time() + 25
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"container exited before socket rc={proc.returncode}")
        if SOCK.exists():
            return proc
        time.sleep(0.2)
    logs = run(["docker", "logs", NAME], timeout=8)
    (OUT / "docker.logs").write_text(logs.stdout + logs.stderr, encoding="utf-8")
    raise RuntimeError("whws socket not ready")


def main() -> int:
    reset_runtime()
    n = int(os.environ.get("PID_SWEEP_N", "1500"))
    proc = None
    result: dict = {"requested_iterations": n}
    try:
        proc = start_container()
        got = run(
            [
                "docker",
                "exec",
                "-e",
                f"SOCK_PATH=/work/{rel(SOCK)}",
                "-e",
                f"N={n}",
                NAME,
                "perl",
                f"/work/{rel(OUT / 'loop_client.pl')}",
            ],
            timeout=max(60, n // 10),
        )
        (OUT / "loop.stdout").write_text(got.stdout, encoding="utf-8")
        (OUT / "loop.stderr").write_text(got.stderr, encoding="utf-8")
        result["loop_returncode"] = got.returncode
        result["loop_stderr_tail"] = got.stderr[-2000:]
        rows = []
        for line in got.stdout.splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                rows.append({"raw": line})
        result["rows_sample_head"] = rows[:5]
        result["rows_sample_tail"] = rows[-5:]
        result["row_count"] = len(rows)
        seq_counts: dict[str, int] = {}
        interesting = []
        for row in rows:
            seq = row.get("recv")
            key = json.dumps(seq, separators=(",", ":")) if isinstance(seq, list) else json.dumps(row, sort_keys=True)
            seq_counts[key] = seq_counts.get(key, 0) + 1
            if isinstance(seq, list) and any(
                '"process","ok":true' in p or "NHNC{" in p or "local-test-flag" in p or "readflag" in p
                for p in seq
            ):
                interesting.append(row)
        result["sequence_counts"] = seq_counts
        result["interesting_rows"] = interesting[:50]
        result["inner_stdout_tail"] = (OUT / "inner.stdout").read_text(errors="replace")[-2000:] if (OUT / "inner.stdout").exists() else ""
        result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        if proc and proc.poll() is None:
            proc.kill()
    summary = {
        "requested_iterations": result.get("requested_iterations"),
        "row_count": result.get("row_count", 0),
        "unique_sequence_count": len(result.get("sequence_counts", {})),
        "sequence_counts": result.get("sequence_counts", {}),
        "interesting_count": len(result.get("interesting_rows", [])),
        "interesting_rows": result.get("interesting_rows", []),
        "loop_returncode": result.get("loop_returncode"),
    }
    result["summary"] = summary
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
