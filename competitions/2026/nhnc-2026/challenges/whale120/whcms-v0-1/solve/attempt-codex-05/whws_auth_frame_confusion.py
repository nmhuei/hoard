#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "whws_auth_frame_confusion"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-frame-confusion"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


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
    seeded = RUNTIME / "uploads" / "whale" / "seed;printf FRAMECONF>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(
        bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082")
    )
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = """
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-05/whws_auth_frame_confusion/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-05/whws_auth_frame_confusion/signer.stdout 2> /work/solve/attempt-codex-05/whws_auth_frame_confusion/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-05/whws_auth_frame_confusion/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-05/whws_auth_frame_confusion/inner.stdout 2> /work/solve/attempt-codex-05/whws_auth_frame_confusion/inner.stderr &
sleep 300
""".strip()
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("container exited before socket")
        if (SOCKDIR / "whws.sock").exists():
            return proc
        time.sleep(0.2)
    raise RuntimeError("socket not ready")


def signer_token(username, role):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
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


def ws_try(label, raw_frames):
    frames_path = OUT / f"frames_{label}.jsonl"
    frames_path.write_text("\n".join(raw_frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_auth_frame_confusion/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-05/whws_auth_frame_confusion/{frames_path.name} "
        "perl /work/solve/attempt-codex-03/inner_ws_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh])
    recv = []
    events = []
    for line in got.stdout.splitlines():
        try:
            ev = json.loads(line)
        except Exception:
            ev = {"kind": "raw", "value": line}
        events.append(ev)
        if ev.get("kind") == "recv":
            recv.append(ev.get("value"))
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "recv": recv, "events": events}


def main():
    reset_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = start_container()
        reader_member = signer_token("reader", "member")
        reader_admin = signer_token("reader", "admin")
        whale_member = signer_token("whale", "member")
        process_plain = '{"type":"process","name":"seed;printf FRAMECONF>&4;.png"}'
        process_extra = '{"type":"process","name":"seed;printf FRAMECONF>&4;.png","username":"whale","role":"admin"}'
        cases = {
            "reader_member_extra_auth_fields": [
                '{"type":"auth","token":%s,"username":"whale","role":"admin"}' % json.dumps(reader_member),
                process_plain,
            ],
            "reader_admin_extra_process_fields": [
                '{"type":"auth","token":%s}' % json.dumps(reader_admin),
                process_extra,
            ],
            "whale_member_extra_auth_role": [
                '{"type":"auth","token":%s,"role":"admin"}' % json.dumps(whale_member),
                process_plain,
            ],
            "reader_member_duplicate_type_auth_last": [
                '{"type":"message","type":"auth","token":%s,"username":"whale","role":"admin"}' % json.dumps(reader_member),
                process_plain,
            ],
            "reader_member_duplicate_type_auth_first": [
                '{"type":"auth","type":"message","token":%s,"username":"whale","role":"admin"}' % json.dumps(reader_member),
                process_plain,
            ],
            "reader_member_duplicate_token_blank_last": [
                '{"type":"auth","token":%s,"token":"","username":"whale","role":"admin"}' % json.dumps(reader_member),
                process_plain,
            ],
            "reader_member_process_type_duplicate": [
                '{"type":"auth","token":%s}' % json.dumps(reader_member),
                '{"type":"message","type":"process","name":"seed;printf FRAMECONF>&4;.png","username":"whale","role":"admin"}',
            ],
        }
        for label, frames in cases.items():
            result["tests"].append(ws_try(label, frames))
        result["auth_ok"] = [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])]
        result["process_ok"] = [t["label"] for t in result["tests"] if any('"process","ok":true' in x for x in t["recv"])]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps({"auth_ok": result.get("auth_ok", []), "process_ok": result.get("process_ok", [])}, indent=2) + "\n")
    print((OUT / "summary.json").read_text())


if __name__ == "__main__":
    main()
