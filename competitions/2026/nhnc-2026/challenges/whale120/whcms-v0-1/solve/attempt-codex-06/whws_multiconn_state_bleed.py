#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "multiconn_state_bleed"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-multiconn"


INNER_PERL = r'''
use strict;
use warnings;
use IO::Socket::INET;
use IO::Socket::UNIX;

my $secret = $ENV{"SECRET"};
my $sock_path = $ENV{"SOCK"};
my $out_path = $ENV{"OUT"};
my $pname = "multi;printf MULTI>&4;.png";

sub jesc {
  my ($s)=@_; $s="" unless defined $s;
  $s =~ s/\\/\\\\/g; $s =~ s/"/\\"/g; $s =~ s/\r/\\r/g; $s =~ s/\n/\\n/g;
  return '"' . $s . '"';
}

sub sign_token {
  my ($u,$r)=@_;
  my $body = '{"username":'.jesc($u).',"role":'.jesc($r).'}';
  for my $try (1..50) {
    my $s = IO::Socket::INET->new(PeerAddr=>"127.0.0.1", PeerPort=>9100, Proto=>"tcp", Timeout=>4);
    if ($s) {
      print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body";
      local $/; my $raw = <$s>; close $s;
      my ($tok) = $raw =~ /"token"\s*:\s*"([^"]+)"/;
      return $tok if $tok;
    }
    select undef, undef, undef, 0.1;
  }
  die "no_token $u/$r";
}

sub recv_exact {
  my ($s,$n)=@_; my $buf="";
  while (length($buf)<$n) { my $tmp=""; my $r=sysread($s,$tmp,$n-length($buf)); return undef unless $r; $buf.=$tmp; }
  return $buf;
}

sub recv_frame {
  my ($s,$timeout)=@_; $timeout = 1 unless defined $timeout;
  eval {
    local $SIG{ALRM}=sub{die "timeout\n"}; alarm $timeout;
    my $h=recv_exact($s,2); alarm 0; return undef unless defined $h;
    my ($b1,$b2)=unpack("CC",$h); my $n=$b2&0x7f;
    if ($n==126) { $n=unpack("n", recv_exact($s,2)); }
    elsif ($n==127) { my @q=unpack("NN", recv_exact($s,8)); $n=$q[0]*4294967296+$q[1]; }
    my $mask=($b2&0x80)?recv_exact($s,4):"";
    my $data=recv_exact($s,$n); return undef unless defined $data;
    if ($mask) { my $out=""; for my $i (0..length($data)-1) { $out .= chr(ord(substr($data,$i,1)) ^ ord(substr($mask,$i%4,1))); } $data=$out; }
    return $data;
  } || undef;
}

sub frame_text {
  my ($txt)=@_; my $mask="Mcon"; my $n=length($txt);
  my $hdr = $n < 126 ? pack("CC",0x81,0x80|$n) : pack("CCn",0x81,0x80|126,$n);
  my $masked=""; for my $i (0..$n-1) { $masked .= chr(ord(substr($txt,$i,1)) ^ ord(substr($mask,$i%4,1))); }
  return $hdr.$mask.$masked;
}

sub open_ws {
  my $s=IO::Socket::UNIX->new(Type=>SOCK_STREAM(), Peer=>$sock_path) or die "ws_connect";
  print $s "GET /ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n";
  my $hs=""; while ($hs !~ /\r\n\r\n/) { my $tmp=""; sysread($s,$tmp,1024); $hs.=$tmp; }
  my @recv=(); my $r=recv_frame($s,1); push @recv,$r if defined $r;
  return ($s,\@recv);
}

sub send_json {
  my ($s,$recvs,$msg)=@_;
  print $s frame_text($msg);
  while (defined(my $r=recv_frame($s,1))) { push @$recvs,$r; }
}

sub auth_msg { my ($tok)=@_; return '{"type":"auth","token":'.jesc($tok).'}'; }
sub proc_msg { return '{"type":"process","name":'.jesc($pname).'}'; }

my $admin = sign_token("whale","admin");
my $member = sign_token("reader","member");
my @rows;

# Keep an authenticated admin connection open while probing other fresh connections.
my ($admin_s,$admin_recv)=open_ws();
send_json($admin_s,$admin_recv,auth_msg($admin));
push @rows, {label=>"admin_conn_auth_open", recv=>[@$admin_recv]};

my ($u1,$u1r)=open_ws();
send_json($u1,$u1r,proc_msg());
push @rows, {label=>"unauth_process_while_admin_open", recv=>[@$u1r]};
close $u1;

my ($m1,$m1r)=open_ws();
send_json($m1,$m1r,auth_msg($member));
send_json($m1,$m1r,proc_msg());
push @rows, {label=>"member_process_while_admin_open", recv=>[@$m1r]};
close $m1;

send_json($admin_s,$admin_recv,proc_msg());
push @rows, {label=>"admin_process_open_baseline", recv=>[@$admin_recv]};
close $admin_s;

my ($u2,$u2r)=open_ws();
send_json($u2,$u2r,proc_msg());
push @rows, {label=>"unauth_process_after_admin_close", recv=>[@$u2r]};
close $u2;

open my $of, ">", $out_path or die $!;
for my $row (@rows) {
  print $of '{"label":'.jesc($row->{label}).',"recv":['.join(",", map { jesc($_) } @{$row->{recv}})."]}\n";
}
close $of;
'''


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def chmod_tree(root):
    for p in root.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def reset_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    src = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in ["data/whcms.sqlite", "data/admin-note.txt", "config/uov_meta.json", "config/uov_public.bin", "logs/uov-selftest.log", "run/uov_private.json", "run/signer_secret"]:
        shutil.copy2(src / rel, RUNTIME / rel)
    seeded = RUNTIME / "uploads" / "whale" / "multi;printf MULTI>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"))
    (OUT / "inner_multiconn.pl").write_text(INNER_PERL)
    chmod_tree(OUT)


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-06/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-06/multiconn_state_bleed/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-06/multiconn_state_bleed/signer.stdout 2> /work/solve/attempt-codex-06/multiconn_state_bleed/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/multiconn_state_bleed/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/multiconn_state_bleed/inner.stdout 2> /work/solve/attempt-codex-06/multiconn_state_bleed/inner.stderr &
echo $! > /work/solve/attempt-codex-06/multiconn_state_bleed/inner.pid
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
    for _ in range(120):
        if proc.poll() is not None:
            raise RuntimeError("container exited before socket")
        if SOCK.exists():
            return proc
        time.sleep(0.2)
    raise RuntimeError("socket not ready")


def main():
    reset_runtime()
    proc = None
    try:
        proc = start_container()
        env = (
            "SECRET=$(cat /run/whcms/signer_secret) "
            "SOCK=/work/solve/attempt-codex-06/multiconn_state_bleed/sock/whws.sock "
            "OUT=/work/solve/attempt-codex-06/multiconn_state_bleed/events.jsonl "
            "perl /work/solve/attempt-codex-06/multiconn_state_bleed/inner_multiconn.pl"
        )
        got = run(["docker", "exec", NAME, "/bin/bash", "-lc", env], timeout=45)
        (OUT / "exec.stdout").write_text(got.stdout)
        (OUT / "exec.stderr").write_text(got.stderr)
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    rows = [json.loads(line) for line in (OUT / "events.jsonl").read_text().splitlines()]
    process_ok = [r["label"] for r in rows if any('"process","ok":true' in x or "MULTI" in x for x in r["recv"])]
    nonadmin_ok = [x for x in process_ok if not x.startswith("admin_")]
    summary = {
        "rows": rows,
        "process_ok_labels": process_ok,
        "nonadmin_process_ok_labels": nonadmin_ok,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    lines = [
        "# Multi-Connection State Bleed",
        "",
        f"- process_ok_labels: `{process_ok}`",
        f"- nonadmin_process_ok_labels: `{nonadmin_ok}`",
        "",
        "## Responses",
    ]
    for row in rows:
        lines.append(f"- `{row['label']}`: `{row['recv']}`")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print((OUT / "summary.md").read_text())


if __name__ == "__main__":
    main()
