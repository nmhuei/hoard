#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "whws_authorization_differential"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex05-authdiff"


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
    # Seed a media file under a shell-metacharacter whale folder. If auth reaches process,
    # this lets us distinguish "not allowed" from the known post-auth ffmpeg path.
    seeded = RUNTIME / "uploads" / "whale" / "seed;printf AUTHDIFF>&4;.png"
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
    sh = f"""
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-05/whws_authorization_differential/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-05/whws_authorization_differential/signer.stdout 2> /work/solve/attempt-codex-05/whws_authorization_differential/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-05/whws_authorization_differential/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-05/whws_authorization_differential/inner.stdout 2> /work/solve/attempt-codex-05/whws_authorization_differential/inner.stderr &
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
            raise RuntimeError("container exited before socket; see docker logs")
        if (SOCKDIR / "whws.sock").exists():
            return proc
        time.sleep(0.2)
    raise RuntimeError("inner websocket socket not ready")


def signer_token(body_obj):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps(body_obj, separators=(",", ":")).encode()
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
            head, _, resp_body = raw.partition("\r\n\r\n")
            status = int(head.split()[1])
            try:
                parsed = json.loads(resp_body)
            except Exception:
                parsed = resp_body
            return {"status": status, "body": parsed, "raw": raw[:1000]}
        time.sleep(0.2)
    return {"status": None, "body": "", "raw": ""}


def ws_try(label, token):
    frames = [
        {"type": "auth", "token": token},
        {"type": "process", "name": "seed;printf AUTHDIFF>&4;.png"},
    ]
    frames_path = OUT / f"frames_{label}.jsonl"
    frames_path.write_text("\n".join(json.dumps(x, separators=(",", ":")) for x in frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_authorization_differential/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-05/whws_authorization_differential/{frames_path.name} "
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
    result = {"cases": []}
    cases = [
        ("reader_member", {"username": "reader", "role": "member"}),
        ("reader_admin", {"username": "reader", "role": "admin"}),
        ("whale_member", {"username": "whale", "role": "member"}),
        ("whale_admin", {"username": "whale", "role": "admin"}),
        ("array_whale_array_admin", {"username": ["whale"], "role": ["admin"]}),
        ("array_reader_array_admin", {"username": ["reader"], "role": ["admin"]}),
        ("nul_whale_reader_admin", {"username": "whale\u0000reader", "role": "admin"}),
        ("nul_reader_whale_admin", {"username": "reader\u0000whale", "role": "admin"}),
        ("whale_nul_member_role", {"username": "whale", "role": "member\u0000admin"}),
        ("whale_admin_nul_role", {"username": "whale", "role": "admin\u0000member"}),
    ]
    try:
        proc = start_container()
        for label, body in cases:
            signed = signer_token(body)
            rec = {"label": label, "request_body": body, "signer": signed}
            token = signed.get("body", {}).get("token") if isinstance(signed.get("body"), dict) else None
            if token:
                rec["token_payload"] = token.split(".", 1)[0]
                rec["ws"] = ws_try(label, token)
            result["cases"].append(rec)
        result["process_ok"] = [
            c["label"] for c in result["cases"]
            if any('"process","ok":true' in x for x in c.get("ws", {}).get("recv", []))
        ]
        result["auth_ok"] = [
            c["label"] for c in result["cases"]
            if any('"auth","ok":true' in x for x in c.get("ws", {}).get("recv", []))
        ]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (OUT / "inner.stderr").exists() else ""
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps({
        "auth_ok": result.get("auth_ok", []),
        "process_ok": result.get("process_ok", []),
        "signer_status": {c["label"]: c["signer"].get("status") for c in result["cases"]},
    }, indent=2) + "\n")
    print((OUT / "summary.json").read_text())


if __name__ == "__main__":
    main()
