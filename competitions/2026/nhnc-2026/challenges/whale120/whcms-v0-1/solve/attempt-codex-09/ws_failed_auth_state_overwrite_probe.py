#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "ws_failed_auth_state_overwrite_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
NAME = f"whcms-codex09-stateov-{os.getpid()}"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
PROCESS_NAME = "stateov;printf STATEOV_HIT>&4;.png"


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


def reset_runtime() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "run", "uploads"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    for source_rel in ["config/uov_public.bin", "run/uov_private.json", "run/signer_secret"]:
        dst = RUNTIME / source_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC_RUNTIME / source_rel, dst)
    seeded = RUNTIME / "uploads" / "whale" / PROCESS_NAME
    seeded.mkdir(parents=True, exist_ok=True)
    (seeded / "tiny.png").write_bytes(
        bytes.fromhex(
            "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
            "0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"
        )
    )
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
    last: str = ""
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


def bad_token(username: str, role: str, variant: str, sig: str) -> str:
    exp = str(int(time.time()) + 86400)
    payload = f"v1|username={username}|role={role}|exp={exp}".encode()
    if variant == "std":
        body = base64.b64encode(payload).decode().rstrip("=")
    elif variant == "std_pad":
        body = base64.b64encode(payload).decode()
    elif variant == "url":
        body = base64.urlsafe_b64encode(payload).decode().rstrip("=")
    else:
        raise ValueError(variant)
    return f"{body}.{sig}"


def ws_raw(label: str, frames: list[str]) -> dict:
    fp = OUT / f"frames_{label}.jsonl"
    fp.write_text("\n".join(frames) + "\n", encoding="utf-8")
    sh = (
        f"SOCK_PATH=/work/{rel(SOCK)} "
        f"FRAMES_JSONL=/work/{rel(fp)} "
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


def j(obj: dict) -> str:
    return json.dumps(obj, separators=(",", ":"))


def recv_payloads(test: dict) -> list[str]:
    return [ev.get("value", "") for ev in test.get("events", []) if ev.get("kind") == "recv"]


def main() -> int:
    reset_runtime()
    proc = None
    result: dict = {"tests": []}
    try:
        proc = start_container()
        tokens = {
            "reader_member": sign_token("reader", "member"),
            "reader_admin": sign_token("reader", "admin"),
            "whale_member": sign_token("whale", "member"),
            "whale_admin": sign_token("whale", "admin"),
        }
        bad_admin_zero = bad_token("whale", "admin", "std", "00" * 40)
        bad_admin_fa = bad_token("whale", "admin", "std", "fa" * 40)
        bad_admin_short = bad_token("whale", "admin", "std", "00")
        bad_admin_url = bad_token("whale", "admin", "url", "00" * 40)
        cases = {
            "control_noauth_process": [
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "control_reader_member_process_message": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "message", "text": "whoami"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "control_whale_admin_process": [
                j({"type": "auth", "token": tokens["whale_admin"]}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_member_then_bad_whale_admin_zero": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "auth", "token": bad_admin_zero}),
                j({"type": "message", "text": "after_bad_zero"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_member_then_bad_whale_admin_fa": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "auth", "token": bad_admin_fa}),
                j({"type": "message", "text": "after_bad_fa"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_member_then_bad_whale_admin_short": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "auth", "token": bad_admin_short}),
                j({"type": "message", "text": "after_bad_short"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_member_then_bad_whale_admin_url": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "auth", "token": bad_admin_url}),
                j({"type": "message", "text": "after_bad_url"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "whale_member_then_bad_whale_admin_zero": [
                j({"type": "auth", "token": tokens["whale_member"]}),
                j({"type": "auth", "token": bad_admin_zero}),
                j({"type": "message", "text": "after_bad_role"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_admin_then_bad_whale_admin_zero": [
                j({"type": "auth", "token": tokens["reader_admin"]}),
                j({"type": "auth", "token": bad_admin_zero}),
                j({"type": "message", "text": "after_bad_user"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_member_then_auth_top_level_admin_fields": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "auth", "username": "whale", "role": "admin", "token": ""}),
                j({"type": "message", "text": "after_top_level"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
            "reader_member_valid_token_plus_top_level_admin_fields": [
                j({"type": "auth", "token": tokens["reader_member"]}),
                j({"type": "auth", "username": "whale", "role": "admin", "token": tokens["reader_member"]}),
                j({"type": "message", "text": "after_valid_plus_fields"}),
                j({"type": "process", "name": PROCESS_NAME}),
            ],
        }
        result["token_prefixes"] = {key: value[:32] for key, value in tokens.items()}
        for label, frames in cases.items():
            result["tests"].append(ws_raw(label, frames))
        result["inner_stdout_tail"] = (OUT / "inner.stdout").read_text(errors="replace")[-4000:] if (OUT / "inner.stdout").exists() else ""
        result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-4000:] if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME], timeout=20)
        if proc and proc.poll() is None:
            proc.kill()

    summary = {
        "test_count": len(result.get("tests", [])),
        "process_ok_or_marker": [
            t["label"]
            for t in result.get("tests", [])
            if any('"process","ok":true' in p or "STATEOV_HIT" in p for p in recv_payloads(t))
        ],
        "auth_true_labels": [
            t["label"]
            for t in result.get("tests", [])
            if any('"auth","ok":true' in p for p in recv_payloads(t))
        ],
        "message_from_values": {
            t["label"]: [p for p in recv_payloads(t) if '"type":"message"' in p]
            for t in result.get("tests", [])
        },
        "recv_by_label": {t["label"]: recv_payloads(t) for t in result.get("tests", [])},
    }
    result["summary"] = summary
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
