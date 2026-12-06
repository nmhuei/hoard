#!/usr/bin/env python3
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "direct_inner_whws_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex03-inner-whws"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    src = ATTEMPT / "docker_runtime_samples" / "run-0"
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
    seeded = RUNTIME / "uploads" / "whale" / "seed;printf INNERSEEDED>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(b"\x89PNG\r\n\x1a\nnotreally")
    for p in OUT.rglob("*"):
        try:
            os.chmod(p, 0o777 if p.is_dir() else 0o666)
        except OSError:
            pass


def tree():
    base = RUNTIME / "uploads"
    return sorted(str(p.relative_to(base)) for p in base.rglob("*")) if base.exists() else []


def start_container():
    run(["docker", "rm", "-f", NAME])
    script = f"""
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-03/direct_inner_whws_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-03/direct_inner_whws_probe/signer.stdout 2> /work/solve/attempt-codex-03/direct_inner_whws_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-03/direct_inner_whws_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-03/direct_inner_whws_probe/inner.stdout 2> /work/solve/attempt-codex-03/direct_inner_whws_probe/inner.stderr &
echo $! > /work/solve/attempt-codex-03/direct_inner_whws_probe/inner.pid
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
        script,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(80):
        if proc.poll() is not None:
            break
        if SOCK.exists():
            st = run(["docker", "exec", NAME, "/bin/bash", "-lc", "ps -ef | grep -E 'whcms-signer|whws_inner|/tmp/whws_inner' | grep -v grep || true"])
            return proc, cmd, st.stdout
        time.sleep(0.25)
    logs = run(["docker", "logs", NAME])
    raise RuntimeError(f"inner socket not ready rc={proc.poll()} logs={logs.stdout}{logs.stderr}")


def signer_token(username, role):
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    body = json.dumps({"username": username, "role": role}, separators=(",", ":")).encode()
    req = (
        b"POST /sign-token HTTP/1.1\r\n"
        b"Host: 127.0.0.1:9100\r\n"
        b"Content-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode()
        + f"x-whcms-internal: {secret}\r\n".encode()
        + b"Connection: close\r\n\r\n"
        + body
    )
    sh = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    attempts = []
    for _ in range(30):
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=5)
        raw = got.stdout.decode("utf-8", "replace")
        attempts.append({
            "rc": got.returncode,
            "stdout_prefix": raw[:120],
            "stdout_hex_prefix": got.stdout[:80].hex(),
            "stderr": got.stderr.decode("utf-8", "replace"),
        })
        if "\r\n\r\n" in raw or "\n\n" in raw:
            head, sep, resp_body = raw.partition("\r\n\r\n")
            if not sep:
                head, _, resp_body = raw.partition("\n\n")
            if head.startswith("HTTP/") and len(head.split()) >= 2 and head.split()[1].isdigit():
                return {"status": int(head.split()[1]), "head": head, "body": resp_body, "attempts": attempts[-3:]}
        time.sleep(0.2)
    return {"status": None, "attempts": attempts[-10:]}


def ws_sequence(label, frames):
    frames_file = OUT / f"frames_{label}.jsonl"
    frames_file.write_text("\n".join(json.dumps(frame, separators=(",", ":")) for frame in frames) + "\n")
    env = (
        "SOCK_PATH=/work/solve/attempt-codex-03/direct_inner_whws_probe/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-03/direct_inner_whws_probe/{frames_file.name} "
        "perl /work/solve/attempt-codex-03/inner_ws_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", env])
    events = []
    for line in got.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            events.append({"kind": "raw", "value": line})
    return {
        "label": label,
        "returncode": got.returncode,
        "stdout": got.stdout,
        "stderr": got.stderr,
        "events": events,
    }


def main():
    copy_runtime()
    result = {"before_tree": tree()}
    proc = None
    try:
        proc, cmd, ps = start_container()
        result["docker_cmd"] = cmd
        result["ps"] = ps
        admin = signer_token("whale", "admin")
        member = signer_token("reader", "member")
        result["signer"] = {"admin": admin, "member": member}
        if admin.get("status") != 200 or member.get("status") != 200:
            result["ws"] = []
            result["error"] = f"signer did not return tokens: admin={admin.get('status')} member={member.get('status')}"
        else:
            admin_token = json.loads(admin["body"])["token"]
            member_token = json.loads(member["body"])["token"]
            seeded = "seed;printf INNERSEEDED>&4;.png"
            fresh = "fresh;printf INNERFRESH>&4;.png"
            tiny = base64.b64encode(b"\x89PNG\r\n\x1a\nprobe").decode()
            result["ws"] = [
                ws_sequence("unauth_process_seeded", [{"type": "process", "name": seeded}]),
                ws_sequence("member_process_seeded", [{"type": "auth", "token": member_token}, {"type": "process", "name": seeded}]),
                ws_sequence("admin_process_seeded", [{"type": "auth", "token": admin_token}, {"type": "process", "name": seeded}]),
                ws_sequence(
                    "admin_upload_like_then_process_fresh",
                    [
                        {"type": "auth", "token": admin_token},
                        {"type": "upload", "name": fresh, "filename": "tiny.png", "data": tiny},
                        {"type": "file", "name": fresh, "filename": "tiny.png", "data": tiny},
                        {"type": "media", "name": fresh, "filename": "tiny.png", "data": tiny},
                        {"type": "process", "name": fresh},
                    ],
                ),
                ws_sequence("admin_rce_file_marker", [
                    {"type": "auth", "token": admin_token},
                    {"type": "process", "name": "ok;id>ADMIN_RCE;.png"},
                ]),
            ]
        time.sleep(1)
        result["after_tree"] = tree()
        marker = RUNTIME / "uploads" / "whale" / "ADMIN_RCE"
        result["admin_rce_marker_exists"] = marker.exists()
        result["admin_rce_marker"] = marker.read_text(errors="replace") if marker.exists() else ""
        result["inner_stdout"] = (OUT / "inner.stdout").read_text(errors="replace") if (OUT / "inner.stdout").exists() else ""
        result["inner_stderr"] = (OUT / "inner.stderr").read_text(errors="replace") if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "admin_sign_status": result.get("signer", {}).get("admin", {}).get("status"),
        "member_sign_status": result.get("signer", {}).get("member", {}).get("status"),
        "before_tree": result.get("before_tree"),
        "after_tree": result.get("after_tree"),
        "ws_summary": [
            {
                "label": item.get("label"),
                "error": item.get("error"),
                "payloads": [
                    recv.get("payload")
                    for event in item.get("events", [])
                    for recv in (event.get("recv") if isinstance(event.get("recv"), list) else [event.get("recv")] if event.get("recv") else [])
                    if isinstance(recv, dict)
                ],
            }
            for item in result.get("ws", [])
        ],
        "admin_rce_marker_exists": result.get("admin_rce_marker_exists"),
        "admin_rce_marker": result.get("admin_rce_marker"),
        "inner_stderr_tail": result.get("inner_stderr", "")[-1000:],
    }, indent=2))


if __name__ == "__main__":
    main()
