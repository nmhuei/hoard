#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import http.client
import json
import os
import shutil
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_duplicate_json_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex08-whws-dup-json"
SIGNER_PORT = 19119
PROCESS_NAME = "dupjson;printf DUPJSON>&4;.png"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def chmod_tree(root: Path):
    for p in root.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "run", "uploads"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    src = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
    for rel in ["config/uov_public.bin", "run/uov_private.json", "run/signer_secret"]:
        shutil.copy2(src / rel, RUNTIME / rel)
    seeded = RUNTIME / "uploads" / "whale" / PROCESS_NAME
    seeded.mkdir(parents=True)
    (seeded / "tiny.png").write_bytes(b"\x89PNG\r\n\x1a\nnotreally")
    (OUT / "sign_one.pl").write_text(
        r'''use strict; use warnings; use IO::Socket::INET;
my $body = $ENV{"BODY"} // die "BODY missing\n";
my $secret = $ENV{"SECRET"} // die "SECRET missing\n";
my $s = IO::Socket::INET->new(PeerAddr=>"127.0.0.1", PeerPort=>9100, Proto=>"tcp", Timeout=>5) or die "connect signer: $!\n";
binmode($s);
print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body";
local $/; my $raw = <$s>; close $s;
if ($raw !~ /^HTTP\/\S+\s+200\b/s) { die $raw; }
if ($raw =~ /"token"\s*:\s*"([^"]+)"/s) { print "$1\n"; exit 0; }
die "token missing\n$raw\n";
'''
    )
    chmod_tree(OUT)


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -euo pipefail
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-08/whws_duplicate_json_probe/sock/whws.sock
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export PRIVATE_KEY_PATH=/run/whcms/uov_private.json
export SIGNER_SECRET_PATH=/run/whcms/signer_secret
export UPLOAD_DIR=/app/uploads
export WS_SOCKET_PATH=/work/solve/attempt-codex-08/whws_duplicate_json_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-08/whws_duplicate_json_probe/signer.stdout 2> /work/solve/attempt-codex-08/whws_duplicate_json_probe/signer.stderr &
gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-08/whws_duplicate_json_probe/inner.stdout 2> /work/solve/attempt-codex-08/whws_duplicate_json_probe/inner.stderr &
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
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(120):
        if SOCK.exists():
            try:
                http.client.HTTPConnection("127.0.0.1", SIGNER_PORT, timeout=0.2).close()
            except Exception:
                pass
            return proc
        if proc.poll() is not None:
            break
        time.sleep(0.25)
    raise RuntimeError("local signer/whws not ready")


def sign_token(username: str, role: str) -> str:
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    last = None
    for _ in range(50):
        try:
            got = run(
                [
                    "docker",
                    "exec",
                    "-e",
                    f"BODY={body.decode()}",
                    "-e",
                    f"SECRET={secret}",
                    NAME,
                    "perl",
                    "/work/solve/attempt-codex-08/whws_duplicate_json_probe/sign_one.pl",
                ],
                timeout=10,
            )
            if got.returncode != 0:
                raise RuntimeError(got.stderr or got.stdout)
            return got.stdout.strip()
        except Exception as e:
            last = e
            time.sleep(0.2)
    raise RuntimeError(f"signer not ready: {last!r}")


def ws_raw(label: str, frames: list[str]):
    fp = OUT / f"frames_{label}.jsonl"
    fp.write_text("\n".join(frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-08/whws_duplicate_json_probe/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-08/whws_duplicate_json_probe/{fp.name} "
        "perl /work/solve/attempt-codex-03/inner_ws_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh], timeout=20)
    events = []
    for line in got.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            events.append({"kind": "raw", "value": line})
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events}


def main():
    copy_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = start_container()
        reader = sign_token("reader", "member")
        whale = sign_token("whale", "admin")
        name = json.dumps(PROCESS_NAME)
        reader_tok = json.dumps(reader)
        whale_tok = json.dumps(whale)
        cases = {
            "baseline_noauth_process": [f'{{"type":"process","name":{name}}}'],
            "baseline_reader_then_process": [f'{{"type":"auth","token":{reader_tok}}}', f'{{"type":"process","name":{name}}}'],
            "baseline_whale_then_process": [f'{{"type":"auth","token":{whale_tok}}}', f'{{"type":"process","name":{name}}}'],
            "dup_type_message_then_process": [f'{{"type":"message","type":"process","text":"hi","name":{name}}}'],
            "dup_type_process_then_message": [f'{{"type":"process","type":"message","text":"hi","name":{name}}}'],
            "oneframe_auth_reader_then_process_type": [f'{{"type":"auth","token":{reader_tok},"type":"process","name":{name}}}'],
            "oneframe_process_then_auth_reader_type": [f'{{"type":"process","name":{name},"type":"auth","token":{reader_tok}}}'],
            "oneframe_auth_whale_then_process_type_control": [f'{{"type":"auth","token":{whale_tok},"type":"process","name":{name}}}'],
            "oneframe_process_then_auth_whale_type_control": [f'{{"type":"process","name":{name},"type":"auth","token":{whale_tok}}}'],
            "escaped_type_key_process": [f'{{"t\\u0079pe":"process","name":{name}}}'],
            "escaped_type_value_process": [f'{{"type":"pro\\u0063ess","name":{name}}}'],
            "type_array_process": [f'{{"type":["process"],"name":{name}}}'],
            "type_object_process": [f'{{"type":{{"x":"process"}},"name":{name}}}'],
            "duplicate_name_safe_then_inject": [f'{{"type":"process","name":"safe.png","name":{name}}}'],
            "duplicate_name_inject_then_safe": [f'{{"type":"process","name":{name},"name":"safe.png"}}'],
        }
        for label, frames in cases.items():
            result["tests"].append(ws_raw(label, frames))
        result["tokens"] = {"reader_prefix": reader[:20], "whale_prefix": whale[:20]}
        result["inner_stdout"] = (OUT / "inner.stdout").read_text(errors="replace") if (OUT / "inner.stdout").exists() else ""
        result["inner_stderr"] = (OUT / "inner.stderr").read_text(errors="replace") if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()

    def payloads(test):
        return [ev.get("value") for ev in test["events"] if ev.get("kind") == "recv"]

    summary = {
        "test_count": len(result["tests"]),
        "process_ok": [
            t["label"]
            for t in result["tests"]
            if any('"process","ok":true' in (p or "") or "DUPJSON" in (p or "") for p in payloads(t))
        ],
        "recv_by_label": {t["label"]: payloads(t) for t in result["tests"]},
    }
    result["summary"] = summary
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
