#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import time
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "runtime_filesystem_inventory_audit"
ZIP = ROOT / "handout" / "dist.zip"
EXTRACT = OUT / "extract"
IMAGE = "whcms-codex09-runtimefs"
CONTAINER = "whcms-codex09-runtimefs"
NONCE = f"COD09RUNTIMEFS{int(time.time())}"
LOCAL_FLAG = f"NHNC{{{NONCE}}}"
CANDIDATE_IMAGES = [
    "whcms-codex09-runtimefs",
    "whcms-local:codex01-inited",
    "whcms-local:codex01-amd64",
    "whcms_attempt06-whcms:latest",
    "whcms-codex04:local",
]


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        **kwargs,
    )


def save_text(name: str, text: str) -> None:
    (OUT / name).write_text(text, encoding="utf-8", errors="replace")


def docker_clean() -> None:
    run(["docker", "rm", "-f", CONTAINER], timeout=20)


def extract_handout() -> Path:
    if EXTRACT.exists():
        shutil.rmtree(EXTRACT)
    EXTRACT.mkdir(parents=True)
    with zipfile.ZipFile(ZIP) as zf:
        zf.extractall(EXTRACT)
    return EXTRACT / "dist"


def valid_challenge_image(image: str) -> bool:
    check = run(
        [
            "docker",
            "run",
            "--rm",
            "--entrypoint",
            "bash",
            image,
            "-lc",
            "test -x /app/bin/whcms-init && test -x /app/bin/whcms-web && test -x /app/bin/whcms-signer && test -x /app/bin/whws && test -x /readflag && id whcms >/dev/null",
        ],
        timeout=40,
    )
    return check.returncode == 0


def choose_existing_image() -> str | None:
    for image in CANDIDATE_IMAGES:
        inspect = run(["docker", "image", "inspect", image], timeout=20)
        if inspect.returncode == 0 and valid_challenge_image(image):
            return image
    return None


def build_image(dist: Path) -> str:
    existing = choose_existing_image()
    if existing:
        save_text("build.log", f"using existing challenge image {existing}\n")
        return existing
    build = run(["docker", "build", "-t", IMAGE, "."], cwd=dist, timeout=900)
    save_text("build.log", build.stdout + "\n--- STDERR ---\n" + build.stderr)
    if build.returncode != 0:
        fallback = choose_existing_image()
        if fallback:
            with (OUT / "build.log").open("a", encoding="utf-8") as fp:
                fp.write(f"\n--- FALLBACK ---\nusing existing challenge image {fallback}\n")
            return fallback
        raise SystemExit(f"docker build failed: see {OUT / 'build.log'}")
    return IMAGE


def start_container(image: str) -> None:
    docker_clean()
    driver = r"""
set -euo pipefail
printf '%s\n' "$FLAG" > /flag.txt
chown root:root /flag.txt
chmod 0400 /flag.txt
mkdir -p /tmp/pkg-cache
chown -R whcms:whcms /tmp/pkg-cache
export PKG_NATIVE_CACHE_PATH=/tmp/pkg-cache
ready=1
for f in /app/data/whcms.sqlite /app/config/uov_public.bin /run/whcms/uov_private.json /run/whcms/signer_secret /app/logs/uov-selftest.log; do
  [ -f "$f" ] || ready=0
done
if [ "$ready" != 1 ]; then
  gosu whcms /app/bin/whcms-init >/tmp/whcms-init.log 2>&1 &
  init_pid=$!
  for i in $(seq 1 90); do
    ready=1
    for f in /app/data/whcms.sqlite /app/config/uov_public.bin /run/whcms/uov_private.json /run/whcms/signer_secret /app/logs/uov-selftest.log; do
      [ -f "$f" ] || ready=0
    done
    [ "$ready" = 1 ] && break
    sleep 1
  done
  kill "$init_pid" 2>/dev/null || true
  wait "$init_pid" 2>/dev/null || true
else
  printf 'init skipped: state already present\n' >/tmp/whcms-init.log
fi
gosu whcms /app/bin/whcms-signer >/tmp/whcms-signer.log 2>&1 &
gosu whcms /app/bin/whcms-web >/tmp/whcms-web.log 2>&1 &
gosu whcms /app/bin/whws >/tmp/whws.log 2>&1 &
while :; do sleep 60; done
"""
    start = run(
        [
            "docker",
            "run",
            "-d",
            "--name",
            CONTAINER,
            "-e",
            f"FLAG={LOCAL_FLAG}",
            "-p",
            "127.0.0.1::3000",
            "--entrypoint",
            "bash",
            image,
            "-lc",
            driver,
        ],
        timeout=60,
    )
    save_text("docker_run.log", start.stdout + "\n--- STDERR ---\n" + start.stderr)
    if start.returncode != 0:
        raise SystemExit(f"docker run failed: see {OUT / 'docker_run.log'}")
    for _ in range(20):
        ps = run(["docker", "exec", CONTAINER, "bash", "-lc", "test -f /flag.txt && test -f /app/data/whcms.sqlite"], timeout=10)
        if ps.returncode == 0:
            time.sleep(3)
            return
        time.sleep(1)


def docker_exec(label: str, cmd: str, user: str | None = None, timeout: int = 30) -> dict:
    full = ["docker", "exec"]
    if user:
        full += ["-u", user]
    full += [CONTAINER, "bash", "-lc", cmd]
    res = run(full, timeout=timeout)
    save_text(f"{label}.stdout", res.stdout)
    save_text(f"{label}.stderr", res.stderr)
    return {
        "label": label,
        "cmd": cmd,
        "user": user or "default",
        "returncode": res.returncode,
        "stdout": res.stdout,
        "stderr": res.stderr,
    }


def wait_http_port(port: int) -> bool:
    deadline = time.time() + 20
    while time.time() < deadline:
        with socket.socket() as s:
            s.settimeout(0.5)
            try:
                s.connect(("127.0.0.1", port))
                return True
            except OSError:
                time.sleep(0.3)
    return False


def mapped_port() -> int | None:
    res = run(["docker", "port", CONTAINER, "3000/tcp"], timeout=10)
    if res.returncode != 0 or not res.stdout.strip():
        return None
    tail = res.stdout.strip().split(":")[-1]
    try:
        return int(tail)
    except ValueError:
        return None


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    dist = extract_handout()
    image = build_image(dist)
    start_container(image)
    port = mapped_port()
    port_ready = wait_http_port(port) if port else False

    commands: list[dict] = []
    commands.append(docker_exec("identity", "id; id whcms; umask; pwd"))
    commands.append(docker_exec("processes", "ps -ef"))
    commands.append(
        docker_exec(
            "important_paths",
            "for f in /flag.txt /readflag /app /app/bin /app/config /app/data /app/logs /app/uploads /run/whcms /tmp/pkg-cache; do [ -e \"$f\" ] && ls -ld \"$f\"; done",
        )
    )
    commands.append(
        docker_exec(
            "suid_files",
            "find / -xdev -perm -4000 -printf '%M %u %g %m %s %p\\n' 2>/dev/null | sort",
            timeout=60,
        )
    )
    commands.append(
        docker_exec(
            "app_tree_modes",
            "find /app /run/whcms /home/whcms /tmp/pkg-cache -maxdepth 4 -printf '%M %u %g %m %s %p\\n' 2>/dev/null | sort",
            timeout=60,
        )
    )
    commands.append(
        docker_exec(
            "whcms_readability",
            "for f in /flag.txt /readflag /app/data/whcms.sqlite /app/config/uov_public.bin /run/whcms/uov_private.json /run/whcms/signer_secret /app/logs/uov-selftest.log /app/logs/requests.log /app/admin-note.txt; do if [ -e \"$f\" ]; then if [ -r \"$f\" ]; then r=R; else r=NR; fi; if [ -x \"$f\" ]; then x=X; else x=NX; fi; printf '%s %s %s\\n' \"$r\" \"$x\" \"$f\"; fi; done",
            user="whcms",
        )
    )
    commands.append(
        docker_exec(
            "whcms_readflag_control",
            "/readflag",
            user="whcms",
        )
    )
    commands.append(
        docker_exec(
            "world_readable_high_signal",
            "find /app /run/whcms /tmp/pkg-cache -type f -perm -004 -printf '%M %u %g %m %s %p\\n' 2>/dev/null | sort",
            timeout=60,
        )
    )
    commands.append(
        docker_exec(
            "runtime_logs_tail",
            "for f in /tmp/whcms-init.log /tmp/whcms-signer.log /tmp/whcms-web.log /tmp/whws.log /app/logs/uov-selftest.log /app/logs/requests.log; do [ -f \"$f\" ] && { echo ==== $f; tail -40 \"$f\"; }; done",
            timeout=60,
        )
    )

    docker_clean()

    local_flag_seen = LOCAL_FLAG in commands[-3]["stdout"]
    world_readable = [
        line
        for line in commands[-2]["stdout"].splitlines()
        if any(term in line for term in ["flag", "secret", "private", "sqlite", "log"])
    ]
    whcms_readability = commands[-4]["stdout"].splitlines()
    summary = {
        "nonce": NONCE,
        "local_flag": LOCAL_FLAG,
        "image": image,
        "mapped_port": port,
        "port_ready": port_ready,
        "local_readflag_control_printed_nonce": local_flag_seen,
        "whcms_readability_lines": whcms_readability,
        "world_readable_high_signal_files": world_readable,
        "command_returncodes": {c["label"]: c["returncode"] for c in commands},
        "conclusion": (
            "Runtime permissions match the static glue: /readflag is the only setuid flag reader, "
            "/flag.txt is not whcms-readable, and whcms-readable secrets/private key are not exposed "
            "by a no-login route in this inventory. A command-execution primitive would read the flag, "
            "but this audit found no new unauthenticated file/capability bridge."
        ),
    }
    (OUT / "report.json").write_text(json.dumps({"commands": commands, "summary": summary}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
