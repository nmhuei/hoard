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
OUT = ATTEMPT / "whws_token_verify_fuzz"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex03-token-fuzz"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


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
rm -f /work/solve/attempt-codex-03/whws_token_verify_fuzz/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-03/whws_token_verify_fuzz/signer.stdout 2> /work/solve/attempt-codex-03/whws_token_verify_fuzz/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-03/whws_token_verify_fuzz/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-03/whws_token_verify_fuzz/inner.stdout 2> /work/solve/attempt-codex-03/whws_token_verify_fuzz/inner.stderr &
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
    for _ in range(80):
        if proc.poll() is not None:
            break
        if (SOCKDIR / "whws.sock").exists():
            return proc
        time.sleep(0.25)
    raise RuntimeError("inner socket not ready")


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
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=5)
        raw = got.stdout.decode("utf-8", "replace")
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            head, _, resp_body = raw.partition("\r\n\r\n")
            return {"status": int(head.split()[1]), "body": resp_body}
        time.sleep(0.2)
    return {"status": None, "body": ""}


def split_token(tok):
    left, sig = tok.split(".", 1)
    padded = left + "=" * ((4 - len(left) % 4) % 4)
    payload = base64.urlsafe_b64decode(padded.encode())
    return payload.decode(), sig


def ws_try(label, token):
    frames = [
        {"type": "auth", "token": token},
        {"type": "process", "name": f"{label};printf TOKFUZZ>&4;.png"},
    ]
    frames_path = OUT / f"frames_{label}.jsonl"
    frames_path.write_text("\n".join(json.dumps(x, separators=(",", ":")) for x in frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-03/whws_token_verify_fuzz/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-03/whws_token_verify_fuzz/{frames_path.name} "
        "perl /work/solve/attempt-codex-03/inner_ws_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh])
    events = []
    payloads = []
    for line in got.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            event = {"kind": "raw", "value": line}
        events.append(event)
        if event.get("kind") == "recv":
            payloads.append(event.get("value"))
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events, "recv_payloads": payloads}


def main():
    copy_runtime()
    proc = None
    result = {}
    try:
        proc = start_container()
        admin_resp = signer_token("whale", "admin")
        member_resp = signer_token("reader", "member")
        result["signer"] = {"admin": admin_resp, "member": member_resp}
        admin = json.loads(admin_resp["body"])["token"]
        member = json.loads(member_resp["body"])["token"]
        admin_payload, admin_sig = split_token(admin)
        member_payload, member_sig = split_token(member)
        future = "4102444800"
        admin_wire = f"v1|username=whale|role=admin|exp={future}"
        reader_wire = f"v1|username=reader|role=member|exp={future}"
        candidates = {
            "valid_admin": admin,
            "valid_member": member,
            "admin_payload_zero_sig": b64url(admin_wire.encode()) + "." + ("00" * 40),
            "admin_payload_fa_sig": b64url(admin_wire.encode()) + "." + ("fa" * 40),
            "admin_payload_random_hex_sig": b64url(admin_wire.encode()) + "." + ("12" * 40),
            "admin_payload_member_sig": b64url(admin_wire.encode()) + "." + member_sig,
            "member_payload_admin_sig": b64url(reader_wire.encode()) + "." + admin_sig,
            "valid_admin_payload_standard_b64_with_padding": base64.b64encode(admin_payload.encode()).decode() + "." + admin_sig,
            "admin_payload_empty_sig": b64url(admin_wire.encode()) + ".",
            "admin_payload_short_sig": b64url(admin_wire.encode()) + "." + ("00" * 39),
            "admin_payload_long_sig": b64url(admin_wire.encode()) + "." + ("00" * 41),
            "admin_extra_field_zero_sig": b64url((admin_wire + "|x=y").encode()) + "." + ("00" * 40),
            "admin_duplicate_fields_zero_sig": b64url((reader_wire + "|username=whale|role=admin").encode()) + "." + ("00" * 40),
            "no_v1_zero_sig": b64url(f"username=whale|role=admin|exp={future}".encode()) + "." + ("00" * 40),
            "two_dot_zero_sig": b64url(admin_wire.encode()) + "." + ("00" * 40) + ".tail",
            "blank": "",
        }
        result["payloads"] = {"admin": admin_payload, "member": member_payload}
        result["tests"] = [ws_try(label, tok) for label, tok in candidates.items()]
        result["accepted"] = [
            t["label"]
            for t in result["tests"]
            if any('"auth","ok":true' in p or '"process","ok":true' in p for p in t["recv_payloads"])
        ]
        result["process_ok"] = [
            t["label"] for t in result["tests"] if any('"process","ok":true' in p for p in t["recv_payloads"])
        ]
        result["inner_stderr"] = (OUT / "inner.stderr").read_text(errors="replace") if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "accepted": result.get("accepted"),
        "process_ok": result.get("process_ok"),
        "test_count": len(result.get("tests", [])),
        "inner_stderr_tail": result.get("inner_stderr", "")[-1000:],
    }, indent=2))


if __name__ == "__main__":
    main()
