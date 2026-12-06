#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import os
import shutil
import subprocess
import time
import unicodedata


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "unicode_comparator_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex08-unicode-comparator"


INNER = r'''
use strict; use warnings; use IO::Socket::INET; use IO::Socket::UNIX;
my ($cases_path,$out_path,$secret,$sock_path)=($ENV{"CASES"},$ENV{"OUT"},$ENV{"SECRET"},$ENV{"SOCK"});
my $pname="unicode;printf UNICODECMP>&4;.png";
sub hx2s{my($h)=@_;$h=~s/\s+//g;return pack("H*",$h);}
sub jesc{my($s)=@_;$s="" unless defined$s;$s=~s/\\/\\\\/g;$s=~s/"/\\"/g;$s=~s/\r/\\r/g;$s=~s/\n/\\n/g;$s=~s/\t/\\t/g;$s=~s/([[:cntrl:]])/sprintf("\\u%04x", ord($1))/eg;return '"'.$s.'"';}
sub sign_case{
  my($body)=@_;
  for my $try(1..30){
    my $s=IO::Socket::INET->new(PeerAddr=>"127.0.0.1",PeerPort=>9100,Proto=>"tcp",Timeout=>4);
    if($s){binmode($s); print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body"; local $/; my $raw=<$s>; close $s; my($status)=$raw=~m{^HTTP/\S+\s+(\d+)}; my($tok)=$raw=~/"token"\s*:\s*"([^"]+)"/; return ($status||0,$tok||"",$raw);}
    select undef,undef,undef,0.1;
  }
  return (0,"","");
}
sub recv_exact{my($s,$n)=@_;my$buf="";while(length($buf)<$n){my$tmp="";my$r=sysread($s,$tmp,$n-length($buf));return undef unless$r;$buf.=$tmp;}return$buf;}
sub recv_frame{
  my($s)=@_; eval{local$SIG{ALRM}=sub{die"timeout\n"};alarm 1;my$h=recv_exact($s,2);alarm 0;return undef unless defined$h;my($b1,$b2)=unpack("CC",$h);my$n=$b2&0x7f;if($n==126){$n=unpack("n",recv_exact($s,2));}elsif($n==127){my@q=unpack("NN",recv_exact($s,8));$n=$q[0]*4294967296+$q[1];}my$mask=($b2&0x80)?recv_exact($s,4):"";my$data=recv_exact($s,$n);return undef unless defined$data;if($mask){my$out="";for my$i(0..length($data)-1){$out.=chr(ord(substr($data,$i,1))^ord(substr($mask,$i%4,1)));}$data=$out;}return$data;}||undef;
}
sub frame_text{my($txt)=@_;my$mask="Unic";my$n=length($txt);my$hdr=$n<126?pack("CC",0x81,0x80|$n):pack("CCn",0x81,0x80|126,$n);my$m="";for my$i(0..$n-1){$m.=chr(ord(substr($txt,$i,1))^ord(substr($mask,$i%4,1)));}return$hdr.$mask.$m;}
sub ws_test{
  my($tok)=@_; my$s=IO::Socket::UNIX->new(Type=>SOCK_STREAM(),Peer=>$sock_path) or die"ws"; print $s "GET /ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n"; my$hs="";while($hs!~/\r\n\r\n/){my$tmp="";sysread($s,$tmp,1024);$hs.=$tmp;}my@recv=();my$r=recv_frame($s);push@recv,$r if defined$r;for my$msg('{"type":"auth","token":'.jesc($tok).'}','{"type":"process","name":'.jesc($pname).'}'){print $s frame_text($msg);while(defined(my$g=recv_frame($s))){push@recv,$g;}}close$s;return@recv;
}
open my$of,">:raw",$out_path or die$!;
open my$cf,"<:raw",$cases_path or die$!;
while(my $line=<$cf>){
  chomp $line; next if $line eq "";
  my($label,$body_hex,$username_repr,$role_repr)=split(/\t/,$line,4);
  my $body=hx2s($body_hex);
  my($status,$tok,$raw)=sign_case($body);
  my @recv=$tok?ws_test($tok):();
  print $of '{"label":'.jesc($label).',"username_repr":'.jesc($username_repr).',"role_repr":'.jesc($role_repr).',"sign_status":'.int($status).',"signed":'.($tok?'true':'false').',"recv":['.join(",",map{jesc($_)}@recv).'],"raw_prefix":'.jesc(substr($raw,0,180))."}\n";
}
close$cf;
close$of;
'''


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def chmod_tree(root: Path):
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
    seeded = RUNTIME / "uploads" / "whale" / "unicode;printf UNICODECMP>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"))
    cases = build_cases()
    (OUT / "cases.json").write_text(json.dumps(cases, ensure_ascii=False, indent=2) + "\n")
    lines = []
    for c in cases:
        body = json.dumps({"username": c["username"], "role": c["role"]}, ensure_ascii=True, separators=(",", ":")).encode()
        lines.append("\t".join([c["label"], body.hex(), ascii(c["username"]), ascii(c["role"])]))
    (OUT / "cases.tsv").write_text("\n".join(lines) + "\n")
    (OUT / "inner_unicode_probe.pl").write_text(INNER)
    chmod_tree(OUT)


def build_cases():
    username_variants = [
        ("u_ascii_whale", "whale"), ("u_trailing_space", "whale "), ("u_trailing_tab", "whale\t"),
        ("u_dot", "whale."), ("u_dash", "whale-"), ("u_underscore", "whale_"),
        ("u_fullwidth", "ｗｈａｌｅ"), ("u_fullwidth_e", "whalｅ"), ("u_combining_accent", "wha\u0301le"),
        ("u_zero_width_space", "wha\u200ble"), ("u_word_joiner", "wha\u2060le"),
        ("u_small_cap_w", "ᴡhale"), ("u_cyrillic_a", "whаle"), ("u_cyrillic_shha", "wһale"),
        ("u_latin_alpha", "whɑle"), ("u_variation_selector", "whale\uFE0F"),
        ("u_nfkc_fullwidth", unicodedata.normalize("NFKC", "ｗｈａｌｅ")),
    ]
    role_variants = [
        ("r_ascii_admin", "admin"), ("r_trailing_space", "admin "), ("r_trailing_tab", "admin\t"),
        ("r_dot", "admin."), ("r_dash", "admin-"), ("r_underscore", "admin_"),
        ("r_fullwidth", "ａｄｍｉｎ"), ("r_cyrillic_i", "admіn"), ("r_cyrillic_a", "аdmin"),
        ("r_zero_width_space", "ad\u200bmin"), ("r_variation_selector", "admin\uFE0F"),
        ("r_nfkc_fullwidth", unicodedata.normalize("NFKC", "ａｄｍｉｎ")),
    ]
    cases = []
    for label, u in username_variants:
        cases.append({"label": label, "username": u, "role": "admin"})
    for label, r in role_variants:
        cases.append({"label": label, "username": "whale", "role": r})
    # Combined NFKC-lookalike cases after independent username/role checks.
    cases.extend([
        {"label": "fullwidth_both", "username": "ｗｈａｌｅ", "role": "ａｄｍｉｎ"},
        {"label": "zero_width_both", "username": "wha\u200ble", "role": "ad\u200bmin"},
    ])
    # Stable unique order.
    seen = set()
    out = []
    for c in cases:
        key = (c["username"], c["role"])
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-08/unicode_comparator_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-08/unicode_comparator_probe/signer.stdout 2> /work/solve/attempt-codex-08/unicode_comparator_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin UPLOAD_DIR=/app/uploads WS_SOCKET_PATH=/work/solve/attempt-codex-08/unicode_comparator_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-08/unicode_comparator_probe/inner.stdout 2> /work/solve/attempt-codex-08/unicode_comparator_probe/inner.stderr &
echo $! > /work/solve/attempt-codex-08/unicode_comparator_probe/inner.pid
sleep 900
""".strip()
    cmd = ["docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64", "-v", f"{CHAL}:/work", "-v", f"{RUNTIME/'data'}:/app/data", "-v", f"{RUNTIME/'config'}:/app/config", "-v", f"{RUNTIME/'logs'}:/app/logs", "-v", f"{RUNTIME/'uploads'}:/app/uploads", "-v", f"{RUNTIME/'run'}:/run/whcms", "--entrypoint", "/bin/bash", IMAGE, "-lc", sh]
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
            "CASES=/work/solve/attempt-codex-08/unicode_comparator_probe/cases.tsv "
            "OUT=/work/solve/attempt-codex-08/unicode_comparator_probe/probe_rows.jsonl "
            "SECRET=$(cat /run/whcms/signer_secret) "
            "SOCK=/work/solve/attempt-codex-08/unicode_comparator_probe/sock/whws.sock "
            "perl /work/solve/attempt-codex-08/unicode_comparator_probe/inner_unicode_probe.pl"
        )
        got = run(["docker", "exec", NAME, "/bin/bash", "-lc", env], timeout=120)
        (OUT / "probe_exec.stdout").write_text(got.stdout)
        (OUT / "probe_exec.stderr").write_text(got.stderr)
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    rows = [json.loads(line) for line in (OUT / "probe_rows.jsonl").read_text(errors="replace").splitlines()]
    signed = [r for r in rows if r.get("signed")]
    auth_ok = [r for r in signed if any('"auth","ok":true' in x for x in r.get("recv", []))]
    process_ok = [r for r in signed if any('"process","ok":true' in x or "UNICODECMP" in x for x in r.get("recv", []))]
    nonbaseline = [r for r in process_ok if r.get("label") not in {"u_ascii_whale", "r_ascii_admin"}]
    summary = {
        "case_count": len(rows),
        "signed_count": len(signed),
        "signed_labels": [r["label"] for r in signed],
        "auth_ok_labels": [r["label"] for r in auth_ok],
        "process_ok_labels": [r["label"] for r in process_ok],
        "nonbaseline_process_ok": [r["label"] for r in nonbaseline],
        "rows": rows,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
