#!/usr/bin/env python3
import itertools
import json
import os
from pathlib import Path
import shutil
import string
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "native_username_collision_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-username-collision"


INNER = r'''
use strict; use warnings; use IO::Socket::INET; use IO::Socket::UNIX;
my ($names_path,$out_path,$secret,$sock_path)=($ENV{"NAMES"},$ENV{"OUT"},$ENV{"SECRET"},$ENV{"SOCK"});
my $pname="ucollide;printf UCOLLIDE>&4;.png";
sub jesc{my($s)=@_;$s="" unless defined$s;$s=~s/\\/\\\\/g;$s=~s/"/\\"/g;$s=~s/\r/\\r/g;$s=~s/\n/\\n/g;return '"'.$s.'"';}
sub sign_name{
  my($name)=@_; my $body='{"username":'.jesc($name).',"role":"admin"}';
  for my $try(1..30){
    my $s=IO::Socket::INET->new(PeerAddr=>"127.0.0.1",PeerPort=>9100,Proto=>"tcp",Timeout=>4);
    if($s){print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body"; local $/; my $raw=<$s>; close $s; my($status)=$raw=~m{^HTTP/\S+\s+(\d+)}; my($tok)=$raw=~/"token"\s*:\s*"([^"]+)"/; return ($status||0,$tok||"");}
    select undef,undef,undef,0.1;
  }
  return (0,"");
}
sub recv_exact{my($s,$n)=@_;my$buf="";while(length($buf)<$n){my$tmp="";my$r=sysread($s,$tmp,$n-length($buf));return undef unless$r;$buf.=$tmp;}return$buf;}
sub recv_frame{
  my($s)=@_; eval{local$SIG{ALRM}=sub{die"timeout\n"};alarm 1;my$h=recv_exact($s,2);alarm 0;return undef unless defined$h;my($b1,$b2)=unpack("CC",$h);my$n=$b2&0x7f;if($n==126){$n=unpack("n",recv_exact($s,2));}elsif($n==127){my@q=unpack("NN",recv_exact($s,8));$n=$q[0]*4294967296+$q[1];}my$mask=($b2&0x80)?recv_exact($s,4):"";my$data=recv_exact($s,$n);return undef unless defined$data;if($mask){my$out="";for my$i(0..length($data)-1){$out.=chr(ord(substr($data,$i,1))^ord(substr($mask,$i%4,1)));}$data=$out;}return$data;}||undef;
}
sub frame_text{my($txt)=@_;my$mask="User";my$n=length($txt);my$hdr=$n<126?pack("CC",0x81,0x80|$n):pack("CCn",0x81,0x80|126,$n);my$m="";for my$i(0..$n-1){$m.=chr(ord(substr($txt,$i,1))^ord(substr($mask,$i%4,1)));}return$hdr.$mask.$m;}
sub ws_test{
  my($tok)=@_; my$s=IO::Socket::UNIX->new(Type=>SOCK_STREAM(),Peer=>$sock_path) or die"ws"; print $s "GET /ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n"; my$hs="";while($hs!~/\r\n\r\n/){my$tmp="";sysread($s,$tmp,1024);$hs.=$tmp;}my@recv=();my$r=recv_frame($s);push@recv,$r if defined$r;for my$msg('{"type":"auth","token":'.jesc($tok).'}','{"type":"process","name":'.jesc($pname).'}'){print $s frame_text($msg);while(defined(my$g=recv_frame($s))){push@recv,$g;}}close$s;return@recv;
}
open my$nf,"<",$names_path or die$!;my@names=map{chomp;$_}<$nf>;close$nf;open my$of,">",$out_path or die$!;
for my$name(@names){eval{my($status,$tok)=sign_name($name);my@recv=$tok?ws_test($tok):();print $of '{"username":'.jesc($name).',"sign_status":'.int($status).',"signed":'.($tok?"true":"false").',"recv":['.join(",",map{jesc($_)}@recv)."]}\n";}or do{print $of '{"username":'.jesc($name).',"error":'.jesc($@)."}\n";};select undef,undef,undef,0.01;}
close$of;
'''


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def names():
    vals = {"whale", "reader", "admin", "member", "root", "guest", "whal", "whale0", "whale1", "xwhale", "whalex", "wha1e"}
    alpha = string.ascii_lowercase + string.digits + "_-"
    for base in ["whale", "reader"]:
        for i in range(len(base)):
            vals.add(base[:i] + base[i + 1 :])
            for ch in alpha:
                vals.add(base[:i] + ch + base[i + 1 :])
                vals.add(base[:i] + ch + base[i:])
        for ch in alpha:
            vals.add(base + ch); vals.add(ch + base)
    for n in range(1, 4):
        for tup in itertools.product("whalerdr012_", repeat=n):
            vals.add("".join(tup))
    return sorted(vals)[:1600]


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
    seeded = RUNTIME / "uploads" / "whale" / "ucollide;printf UCOLLIDE>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"))
    (OUT / "names.txt").write_text("\n".join(names()) + "\n")
    (OUT / "inner_username_probe.pl").write_text(INNER)
    chmod_tree(OUT)


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-06/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-06/native_username_collision_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-06/native_username_collision_probe/signer.stdout 2> /work/solve/attempt-codex-06/native_username_collision_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/native_username_collision_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/native_username_collision_probe/inner.stdout 2> /work/solve/attempt-codex-06/native_username_collision_probe/inner.stderr &
echo $! > /work/solve/attempt-codex-06/native_username_collision_probe/inner.pid
sleep 900
""".strip()
    cmd = ["docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64", "-v", f"{CHAL}:/work", "-v", f"{RUNTIME/'data'}:/app/data", "-v", f"{RUNTIME/'config'}:/app/config", "-v", f"{RUNTIME/'logs'}:/app/logs", "-v", f"{RUNTIME/'uploads'}:/app/uploads", "-v", f"{RUNTIME/'run'}:/run/whcms", "--entrypoint", "/bin/bash", IMAGE, "-lc", sh]
    proc = subprocess.Popen(cmd, stdout=(OUT/"docker.stdout").open("wb"), stderr=(OUT/"docker.stderr").open("wb"))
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
        env = "NAMES=/work/solve/attempt-codex-06/native_username_collision_probe/names.txt OUT=/work/solve/attempt-codex-06/native_username_collision_probe/probe_rows.jsonl SECRET=$(cat /run/whcms/signer_secret) SOCK=/work/solve/attempt-codex-06/native_username_collision_probe/sock/whws.sock perl /work/solve/attempt-codex-06/native_username_collision_probe/inner_username_probe.pl"
        got = run(["docker", "exec", NAME, "/bin/bash", "-lc", env], timeout=180)
        (OUT / "probe_exec.stdout").write_text(got.stdout)
        (OUT / "probe_exec.stderr").write_text(got.stderr)
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    rows = [json.loads(line) for line in (OUT / "probe_rows.jsonl").read_text(errors="replace").splitlines()]
    signed = [r for r in rows if r.get("signed")]
    auth_ok = [r for r in signed if any('"auth","ok":true' in x for x in r.get("recv", []))]
    process_ok = [r for r in signed if any('"process","ok":true' in x or "UCOLLIDE" in x for x in r.get("recv", []))]
    nonwhale_ok = [r for r in process_ok if r.get("username") != "whale"]
    summary = {
        "candidate_count": len(rows),
        "signed_count": len(signed),
        "signed_usernames": [r["username"] for r in signed[:200]],
        "auth_ok_usernames": [r["username"] for r in auth_ok],
        "process_ok_usernames": [r["username"] for r in process_ok],
        "nonwhale_process_ok_usernames": [r["username"] for r in nonwhale_ok],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    lines = ["# Native Username Collision Probe", "", f"- candidate_count: `{summary['candidate_count']}`", f"- signed_count: `{summary['signed_count']}`", f"- auth_ok_usernames: `{summary['auth_ok_usernames']}`", f"- process_ok_usernames: `{summary['process_ok_usernames']}`", f"- nonwhale_process_ok_usernames: `{summary['nonwhale_process_ok_usernames']}`", "", "## Signed Usernames Prefix"]
    for u in summary["signed_usernames"][:80]:
        lines.append(f"- `{u}`")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print((OUT / "summary.md").read_text())


if __name__ == "__main__":
    main()
