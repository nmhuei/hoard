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
OUT = ATTEMPT / "native_json_shadow_key_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
NAME = f"whcms-codex09-jsonshadow-{os.getpid()}"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
PROCESS_NAME = "shadow"


PNG_1X1 = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
    "0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"
)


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


def chmod_tree(root: Path) -> None:
    for p in root.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def write_helpers() -> None:
    (OUT / "sign_one.pl").write_text(
        r'''use strict; use warnings; use IO::Socket::INET;
my $body = $ENV{"BODY"} // die "BODY missing\n";
my $secret = $ENV{"SECRET"} // die "SECRET missing\n";
my $s = IO::Socket::INET->new(PeerAddr=>"127.0.0.1", PeerPort=>9100, Proto=>"tcp", Timeout=>5) or die "connect signer: $!\n";
binmode($s);
print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body";
local $/;
my $raw = <$s>;
close $s;
if ($raw !~ /^HTTP\/\S+\s+200\b/s) { die $raw; }
if ($raw =~ /"token"\s*:\s*"([^"]+)"/s) { print "$1\n"; exit 0; }
die "token missing\n$raw\n";
''',
        encoding="utf-8",
    )
    (OUT / "client_hex.pl").write_text(
        r'''use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $frames_path = $ENV{"FRAMES_HEX"} // die "FRAMES_HEX missing\n";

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
    return {"opcode" => ($b1 & 0x0f), "payload" => $data};
}

sub send_frame {
    my ($sock, $text) = @_;
    my $len = length($text);
    my $mask = "Codx";
    my $hdr;
    if ($len < 126) {
        $hdr = pack("CC", 0x81, 0x80 | $len);
    } elsif ($len < 65536) {
        $hdr = pack("CCn", 0x81, 0x80 | 126, $len);
    } else {
        die "frame too long\n";
    }
    my @m = unpack("C4", $mask);
    my @d = unpack("C*", $text);
    for my $i (0..$#d) {
        $d[$i] ^= $m[$i % 4];
    }
    print $sock $hdr . $mask . pack("C*", @d);
}

sub emit {
    my ($kind, $value) = @_;
    my $hex = unpack("H*", $value // "");
    print "{\"kind\":\"" . esc($kind) . "\",\"value\":\"" . esc($value) . "\",\"hex\":\"$hex\"}\n";
}

my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
if (!$sock) {
    emit("connect_error", "$!");
    exit 2;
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
emit("handshake", $hs);
my $first = recv_frame($sock, 1.0);
emit("recv", $first->{"payload"}) if defined $first;

open(my $fh, "<", $frames_path) or die "open frames: $!\n";
while (my $line = <$fh>) {
    chomp $line;
    next if $line eq "";
    my $payload = pack("H*", $line);
    emit("send", $payload);
    send_frame($sock, $payload);
    for (1..5) {
        my $r = recv_frame($sock, 0.8);
        last unless defined $r;
        emit("recv", $r->{"payload"});
    }
}
close($fh);
close($sock);
''',
        encoding="utf-8",
    )


def reset_runtime() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "run", "uploads/whale", "uploads/reader"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    for source_rel in ["config/uov_public.bin", "run/uov_private.json", "run/signer_secret"]:
        dst = RUNTIME / source_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / source_rel, dst)
    (RUNTIME / "uploads" / "whale" / "photo.png").write_bytes(PNG_1X1)
    write_helpers()
    chmod_tree(OUT)


def start_container() -> subprocess.Popen[bytes]:
    run(["docker", "rm", "-f", NAME], timeout=20)
    sh = f"""
set -euo pipefail
cp /work/{rel(INNER)} /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/{rel(SOCK)}
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export PRIVATE_KEY_PATH=/run/whcms/uov_private.json
export SIGNER_SECRET_PATH=/run/whcms/signer_secret
export UPLOAD_DIR=/app/uploads
export WS_SOCKET_PATH=/work/{rel(SOCK)}
gosu whcms /app/bin/whcms-signer > /work/{rel(OUT / 'signer.stdout')} 2> /work/{rel(OUT / 'signer.stderr')} &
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
        "-v",
        f"{RUNTIME / 'run'}:/run/whcms",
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
    deadline = time.time() + 35
    while time.time() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"container exited before socket rc={proc.returncode}")
        if SOCK.exists():
            return proc
        time.sleep(0.25)
    logs = run(["docker", "logs", NAME], timeout=15)
    (OUT / "docker.logs").write_text(logs.stdout + logs.stderr, encoding="utf-8")
    raise RuntimeError("whws socket not ready")


def sign_token(username: str, role: str) -> str:
    body = json.dumps({"username": username, "role": role}, separators=(",", ":"))
    secret = (RUNTIME / "run" / "signer_secret").read_text(encoding="utf-8").strip()
    last = ""
    for _ in range(50):
        got = run(
            [
                "docker",
                "exec",
                "-e",
                f"BODY={body}",
                "-e",
                f"SECRET={secret}",
                NAME,
                "perl",
                f"/work/{rel(OUT / 'sign_one.pl')}",
            ],
            timeout=10,
        )
        last = got.stderr + got.stdout
        if got.returncode == 0 and got.stdout.strip():
            return got.stdout.strip()
        time.sleep(0.2)
    raise RuntimeError(f"signer did not return token: {last[-800:]}")


def ws_bytes(label: str, frames: list[bytes]) -> dict:
    fp = OUT / f"frames_{label}.hex"
    fp.write_text("\n".join(frame.hex() for frame in frames) + "\n", encoding="utf-8")
    sh = (
        f"SOCK_PATH=/work/{rel(SOCK)} "
        f"FRAMES_HEX=/work/{rel(fp)} "
        f"perl /work/{rel(OUT / 'client_hex.pl')}"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh], timeout=20)
    events = []
    for line in got.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            events.append({"kind": "raw", "value": line})
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events}


def b(s: str) -> bytes:
    return s.encode("utf-8")


def j(obj: dict) -> bytes:
    return json.dumps(obj, separators=(",", ":")).encode("utf-8")


def recv_payloads(test: dict) -> list[str]:
    return [ev.get("value", "") for ev in test.get("events", []) if ev.get("kind") == "recv"]


def main() -> int:
    reset_runtime()
    proc = None
    result: dict = {"tests": []}
    invalid_labels = {
        "invalid_hidden_process_in_string_noauth",
        "invalid_hidden_message_in_string_noauth",
        "invalid_hidden_process_before_real_message",
        "invalid_hidden_auth_valid_control",
        "invalid_hidden_auth_bad_before_valid",
        "invalid_hidden_process_after_valid_auth",
    }
    try:
        proc = start_container()
        tokens = {
            "whale_admin": sign_token("whale", "admin"),
            "reader_member": sign_token("reader", "member"),
        }
        valid_admin_auth = j({"type": "auth", "token": tokens["whale_admin"]})
        normal_process = j({"type": "process", "name": PROCESS_NAME})
        normal_message = j({"type": "message", "text": "shadow-msg"})
        hidden_admin_auth = b('{"note":"aaa "type":"auth","token":"') + tokens["whale_admin"].encode() + b('"}')
        hidden_bad_then_valid = (
            b('{"note":"aaa "type":"auth","token":"badtoken" "token":"')
            + tokens["whale_admin"].encode()
            + b('"}')
        )
        escaped_hidden_process = j({"note": f'aaa "type":"process","name":"{PROCESS_NAME}"'})
        escaped_hidden_auth = j({"note": f'aaa "type":"auth","token":"{tokens["whale_admin"]}"'})
        cases: dict[str, list[bytes]] = {
            "control_missing_type_bad_request": [j({"note": "no type"})],
            "control_noauth_process": [normal_process],
            "invalid_hidden_process_in_string_noauth": [
                b(f'{{"note":"aaa "type":"process","name":"{PROCESS_NAME}"}}')
            ],
            "invalid_hidden_message_in_string_noauth": [
                b('{"note":"aaa "type":"message","text":"shadow-msg"}')
            ],
            "escaped_hidden_process_valid_json": [escaped_hidden_process],
            "invalid_hidden_process_before_real_message": [
                b(
                    f'{{"note":"aaa "type":"process","name":"{PROCESS_NAME}"",'
                    f'"type":"message","text":"later"}}'
                )
            ],
            "valid_type_process_after_ordinary_note": [
                b(f'{{"note":"ordinary","type":"process","name":"{PROCESS_NAME}"}}')
            ],
            "invalid_hidden_auth_valid_control": [
                hidden_admin_auth,
                normal_message,
                normal_process,
            ],
            "escaped_hidden_auth_valid_json_no_dispatch": [
                escaped_hidden_auth,
                normal_message,
            ],
            "invalid_hidden_auth_bad_before_valid": [
                hidden_bad_then_valid,
                normal_message,
            ],
            "control_valid_admin_normal_process": [
                valid_admin_auth,
                normal_process,
            ],
            "invalid_hidden_process_after_valid_auth": [
                valid_admin_auth,
                b(f'{{"note":"aaa "type":"process","name":"{PROCESS_NAME}"}}'),
            ],
            "nul_prefix_before_type": [
                b"\x00" + normal_process,
            ],
            "nul_after_type_before_name_after_valid_auth": [
                valid_admin_auth,
                b('{"type":"process"\x00,"name":"shadow"}'),
            ],
        }
        result["token_prefixes"] = {key: value[:32] for key, value in tokens.items()}
        result["case_notes"] = {
            "invalid_labels": sorted(invalid_labels),
            "goal": "Measure native strstr-based field extraction on invalid JSON and embedded keys.",
        }
        for label, frames in cases.items():
            result["tests"].append(ws_bytes(label, frames))
        result["inner_stdout_tail"] = (OUT / "inner.stdout").read_text(errors="replace")[-4000:] if (OUT / "inner.stdout").exists() else ""
        result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-4000:] if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        if proc and proc.poll() is None:
            proc.kill()

    recv_by_label = {t["label"]: recv_payloads(t) for t in result.get("tests", [])}
    noauth_labels = [
        "control_noauth_process",
        "invalid_hidden_process_in_string_noauth",
        "invalid_hidden_message_in_string_noauth",
        "escaped_hidden_process_valid_json",
        "invalid_hidden_process_before_real_message",
        "valid_type_process_after_ordinary_note",
        "nul_prefix_before_type",
    ]
    summary = {
        "test_count": len(result.get("tests", [])),
        "recv_by_label": recv_by_label,
        "invalid_json_dispatched_not_bad_request": [
            label
            for label in sorted(invalid_labels)
            if any("bad request" not in p for p in recv_by_label.get(label, [])[1:])
        ],
        "auth_true_labels": [
            label for label, payloads in recv_by_label.items() if any('"auth","ok":true' in p for p in payloads)
        ],
        "process_ok_labels": [
            label for label, payloads in recv_by_label.items() if any('"process","ok":true' in p for p in payloads)
        ],
        "remote_relevant_noauth_process_or_flag": [
            label
            for label in noauth_labels
            if any('"process","ok":true' in p or "NHNC{" in p or "local-test-flag" in p for p in recv_by_label.get(label, []))
        ],
        "nul_case_payloads": {
            label: recv_by_label.get(label, [])
            for label in ["nul_prefix_before_type", "nul_after_type_before_name_after_valid_auth"]
        },
    }
    result["summary"] = summary
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
