#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_state_seed_differential_probe"
RUNTIME = OUT / "runtime"
SRC_RUNTIME = CHAL / "solve" / "attempt-codex-03" / "docker_runtime_samples" / "run-0"
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
CLIENT = CHAL / "solve" / "attempt-codex-03" / "inner_ws_client.pl"
IMAGE = os.environ.get("WHCMS_IMAGE", "whcms-codex03-init:latest")
STATE_OFF = 0x12020
DEFAULT_STATE = 0x9E3779B97F4A7C15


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


def patch_state(dst: Path, value: int) -> None:
    data = bytearray(INNER.read_bytes())
    data[STATE_OFF : STATE_OFF + 8] = struct.pack("<Q", value & 0xFFFFFFFFFFFFFFFF)
    dst.write_bytes(data)
    os.chmod(dst, 0o755)


def reset_runtime() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "variants").mkdir(parents=True, exist_ok=True)
    for sub in ["config", "uploads/whale"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_RUNTIME / "config" / "uov_public.bin", RUNTIME / "config" / "uov_public.bin")
    (RUNTIME / "uploads" / "whale" / "photo.png").write_bytes(
        bytes.fromhex(
            "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
            "0000000c4944415408d763f8ffff3f0005fe02fea73581e70000000049454e44ae426082"
        )
    )
    frames = [
        {"type": "message", "text": "seed-msg"},
        {"type": "process", "name": "seed"},
        {"type": "debug", "cmd": "/readflag"},
        {"note": 'aaa "type":"process","name":"seed"'},
    ]
    (OUT / "frames.jsonl").write_text(
        "\n".join(json.dumps(frame, separators=(",", ":")) for frame in frames) + "\n",
        encoding="utf-8",
    )


def start_variant(label: str, elf: Path) -> tuple[subprocess.Popen[bytes], Path, str]:
    sockdir = OUT / label / "sock"
    sockdir.mkdir(parents=True, exist_ok=True)
    sock = sockdir / "whws.sock"
    name = f"whcms-codex09-stateseed-{label}-{os.getpid()}"
    run(["docker", "rm", "-f", name], timeout=15)
    sh = f"""
set -euo pipefail
cp /work/{rel(elf)} /tmp/whws_variant
chmod 755 /tmp/whws_variant
rm -f /work/{rel(sock)}
export PUBLIC_KEY_PATH=/app/config/uov_public.bin
export UPLOAD_DIR=/app/uploads
export WS_SOCKET_PATH=/work/{rel(sock)}
gosu whcms /tmp/whws_variant > /work/{rel(OUT / label / 'inner.stdout')} 2> /work/{rel(OUT / label / 'inner.stderr')} &
sleep 300
""".strip()
    cmd = [
        "docker",
        "run",
        "--name",
        name,
        "--rm",
        "--platform",
        "linux/amd64",
        "-v",
        f"{CHAL}:/work",
        "-v",
        f"{RUNTIME / 'config'}:/app/config",
        "-v",
        f"{RUNTIME / 'uploads'}:/app/uploads",
        "--entrypoint",
        "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(
        cmd,
        stdout=(OUT / label / "docker.stdout").open("wb"),
        stderr=(OUT / label / "docker.stderr").open("wb"),
        env=docker_env(),
    )
    deadline = time.time() + 12
    while time.time() < deadline:
        if proc.poll() is not None:
            break
        if sock.exists():
            return proc, sock, name
        time.sleep(0.2)
    return proc, sock, name


def ws_probe(label: str, sock: Path, name: str) -> dict:
    sh = (
        f"SOCK_PATH=/work/{rel(sock)} "
        f"FRAMES_JSONL=/work/{rel(OUT / 'frames.jsonl')} "
        f"perl /work/{rel(CLIENT)}"
    )
    got = run(["docker", "exec", name, "/bin/bash", "-lc", sh], timeout=15)
    events = []
    for line in got.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            events.append({"kind": "raw", "value": line})
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events}


def recv_payloads(test: dict) -> list[str]:
    return [ev.get("value", "") for ev in test.get("events", []) if ev.get("kind") == "recv"]


def main() -> int:
    reset_runtime()
    seeds = {
        "default_copy": DEFAULT_STATE,
        "small_canary_0220": 0x220,
        "small_main_0440": 0x440,
        "default_low_canary_0220": (DEFAULT_STATE & ~0x3E0) | 0x220,
        "default_low_main_0440": (DEFAULT_STATE & ~0x7C0) | 0x440,
        "allones_low_canary_0220": (0xFFFFFFFFFFFFFFFF & ~0x3E0) | 0x220,
    }
    result: dict = {"state_offset": hex(STATE_OFF), "default_state": hex(DEFAULT_STATE), "variants": []}
    for label, seed in seeds.items():
        variant_dir = OUT / label
        variant_dir.mkdir(parents=True, exist_ok=True)
        elf = OUT / "variants" / f"{label}.elf"
        patch_state(elf, seed)
        proc = None
        name = ""
        entry: dict = {
            "label": label,
            "seed": hex(seed),
            "seed_and_3e0": hex(seed & 0x3E0),
            "seed_and_7c0": hex(seed & 0x7C0),
        }
        try:
            proc, sock, name = start_variant(label, elf)
            entry["socket_ready"] = sock.exists()
            entry["container_running"] = proc.poll() is None
            if sock.exists() and proc.poll() is None:
                probe = ws_probe(label, sock, name)
                entry["probe"] = probe
                entry["recv_payloads"] = recv_payloads(probe)
            logs = run(["docker", "logs", name], timeout=8) if name else subprocess.CompletedProcess([], 1, "", "")
            entry["docker_logs_tail"] = (logs.stdout + logs.stderr)[-2000:]
            for logname in ["inner.stdout", "inner.stderr", "docker.stdout", "docker.stderr"]:
                fp = variant_dir / logname
                if fp.exists():
                    entry[f"{logname}_tail"] = fp.read_text(errors="replace")[-2000:]
        finally:
            if name:
                run(["docker", "rm", "-f", name], timeout=15)
            if proc and proc.poll() is None:
                proc.kill()
        result["variants"].append(entry)
    default_payloads = next(
        (v.get("recv_payloads", []) for v in result["variants"] if v["label"] == "default_copy"),
        [],
    )
    summary = {
        "variant_count": len(result["variants"]),
        "ready_labels": [v["label"] for v in result["variants"] if v.get("socket_ready")],
        "recv_by_label": {v["label"]: v.get("recv_payloads", []) for v in result["variants"]},
        "differs_from_default": [
            v["label"] for v in result["variants"] if v.get("recv_payloads", []) != default_payloads
        ],
        "process_ok_or_flag": [
            v["label"]
            for v in result["variants"]
            if any('"process","ok":true' in p or "NHNC{" in p or "local-test-flag" in p for p in v.get("recv_payloads", []))
        ],
        "failed_to_listen": [
            v["label"] for v in result["variants"] if not v.get("socket_ready")
        ],
    }
    result["summary"] = summary
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
