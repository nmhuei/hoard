#!/usr/bin/env python3
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "signed_separator_semantics"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-signed-separators"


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
    seeded = RUNTIME / "uploads" / "whale" / "sep;printf SEPSEM>&4;.png"
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(
        bytes.fromhex(
            "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
            "0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"
        )
    )
    chmod_tree(OUT)


def start_container():
    run(["docker", "rm", "-f", NAME])
    sh = f"""
set -eu
cp /work/solve/attempt-codex-06/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-06/signed_separator_semantics/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-06/signed_separator_semantics/signer.stdout 2> /work/solve/attempt-codex-06/signed_separator_semantics/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/signed_separator_semantics/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/signed_separator_semantics/inner.stdout 2> /work/solve/attempt-codex-06/signed_separator_semantics/inner.stderr &
echo $! > /work/solve/attempt-codex-06/signed_separator_semantics/inner.pid
sleep 900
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
        f"{RUNTIME / 'data'}:/app/data",
        "-v",
        f"{RUNTIME / 'config'}:/app/config",
        "-v",
        f"{RUNTIME / 'logs'}:/app/logs",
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
        if proc.poll() is not None:
            raise RuntimeError("container exited before socket")
        if SOCK.exists():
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
    attempts = []
    for _ in range(30):
        got = subprocess.run(
            ["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh],
            input=req,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=8,
        )
        raw = got.stdout.decode("utf-8", "replace")
        attempts.append({"rc": got.returncode, "stdout_prefix": raw[:180], "stderr": got.stderr.decode("utf-8", "replace")})
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            head, _, resp_body = raw.partition("\r\n\r\n")
            status = int(head.split()[1])
            parsed = None
            if resp_body.startswith("{"):
                parsed = json.loads(resp_body)
            return {"status": status, "body": resp_body, "json": parsed, "attempts": attempts[-3:]}
        time.sleep(0.2)
    return {"status": None, "attempts": attempts[-5:]}


def decode_token_payload(token):
    left = token.split(".", 1)[0]
    padded = left + "=" * ((4 - len(left) % 4) % 4)
    raw = base64.urlsafe_b64decode(padded.encode())
    return raw.decode("utf-8", "replace")


def ws_try(label, token):
    seeded = "sep;printf SEPSEM>&4;.png"
    frames = [
        json.dumps({"type": "auth", "token": token}, separators=(",", ":")),
        json.dumps({"type": "process", "name": seeded}, separators=(",", ":")),
    ]
    frames_path = OUT / f"frames_{label}.jsonl"
    frames_path.write_text("\n".join(frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-06/signed_separator_semantics/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-06/signed_separator_semantics/{frames_path.name} "
        "perl /work/solve/attempt-codex-06/inner_ws_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh], timeout=12)
    events = []
    recv = []
    for line in got.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            ev = {"kind": "raw", "value": line}
        events.append(ev)
        if ev.get("kind") == "recv":
            recv.append(ev.get("value"))
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "recv": recv, "events": events}


def main():
    reset_runtime()
    proc = None
    result = {"cases": [], "tests": []}
    # Separators target the native verifier's payload parser, not the UOV math.
    cases = [
        ("baseline_member", "reader", "member"),
        ("baseline_admin", "whale", "admin"),
        ("username_embeds_admin_role", "reader|role=admin", "member"),
        ("username_embeds_admin_role_exp", "reader|role=admin|exp=4102444800", "member"),
        ("username_whale_embeds_admin_then_member", "whale|role=admin|exp=4102444800", "member"),
        ("role_embeds_admin_after_member", "reader", "member|role=admin"),
        ("role_embeds_username_whale_admin", "reader", "member|username=whale|role=admin"),
        ("role_admin_with_trailing_member_field", "whale", "admin|role=member"),
        ("username_second_username_whale", "reader|username=whale", "admin"),
        ("username_query_style_role_admin", "reader&role=admin", "member"),
        ("role_query_style_admin", "member&role=admin", "member"),
        ("username_newline_admin_role", "reader\nrole=admin", "member"),
        ("role_newline_admin", "member\nadmin", "member"),
    ]
    try:
        proc = start_container()
        for label, username, role in cases:
            signed = signer_token(username, role)
            entry = {"label": label, "username": username, "role": role, "signer": signed}
            if signed.get("status") == 200 and signed.get("json", {}).get("token"):
                token = signed["json"]["token"]
                entry["payload"] = decode_token_payload(token)
                result["tests"].append(ws_try(label, token))
            result["cases"].append(entry)

        result["accepted"] = [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])]
        result["process_ok"] = [t["label"] for t in result["tests"] if any('"process","ok":true' in x for x in t["recv"])]
        result["process_exfil"] = [t["label"] for t in result["tests"] if any("SEPSEM" in x for x in t["recv"])]
        result["recv_by_label"] = {t["label"]: t["recv"] for t in result["tests"]}
        result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "case_count": len(cases),
        "signed_count": sum(1 for c in result["cases"] if c.get("signer", {}).get("status") == 200),
        "accepted": result.get("accepted", []),
        "process_ok": result.get("process_ok", []),
        "process_exfil": result.get("process_exfil", []),
        "recv_by_label": result.get("recv_by_label", {}),
        "inner_stderr_tail": result.get("inner_stderr_tail", ""),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
