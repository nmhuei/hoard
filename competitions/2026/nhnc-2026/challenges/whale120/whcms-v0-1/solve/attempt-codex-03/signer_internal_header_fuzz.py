#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "signer_internal_header_fuzz"
RUNTIME = OUT / "runtime"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex03-signer-header"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["data", "config", "logs", "uploads", "run"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    src = ATTEMPT / "docker_runtime_samples" / "run-0"
    for rel in [
        "config/uov_meta.json",
        "config/uov_public.bin",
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
    sh = (
        "set -eu; "
        "gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-03/signer_internal_header_fuzz/signer.stdout 2> /work/solve/attempt-codex-03/signer_internal_header_fuzz/signer.stderr & "
        "sleep 300"
    )
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(OUT / "docker.stdout").open("wb"), stderr=(OUT / "docker.stderr").open("wb"))
    for _ in range(60):
        if proc.poll() is not None:
            break
        if raw_http([("x-whcms-internal", (RUNTIME / "run" / "signer_secret").read_text().strip())])["status"] == 200:
            return proc
        time.sleep(0.25)
    raise RuntimeError("signer not ready")


def raw_http(headers):
    body = json.dumps({"username": "whale", "role": "admin"}, separators=(",", ":")).encode()
    lines = [
        "POST /sign-token HTTP/1.1",
        "Host: 127.0.0.1:9100",
        "Content-Type: application/json",
        f"Content-Length: {len(body)}",
    ]
    for name, value in headers:
        if name is None:
            lines.append(value)
        else:
            lines.append(f"{name}: {value}")
    lines += ["Connection: close", "", ""]
    req = ("\r\n".join(lines)).encode() + body
    sh = "cat >/tmp/codex_req; exec 3<>/dev/tcp/127.0.0.1/9100; cat /tmp/codex_req >&3; cat <&3"
    got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
    raw = got.stdout.decode("utf-8", "replace")
    status = None
    resp_body = ""
    head = ""
    if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
        head, _, resp_body = raw.partition("\r\n\r\n")
        parts = head.split()
        if len(parts) >= 2 and parts[1].isdigit():
            status = int(parts[1])
    return {
        "status": status,
        "head": head,
        "body": resp_body[:260],
        "stdout_prefix": raw[:260],
        "stderr": got.stderr.decode("utf-8", "replace"),
    }


def main():
    copy_runtime()
    secret = (RUNTIME / "run" / "signer_secret").read_text().strip()
    proc = None
    result = {"secret_len": len(secret), "tests": []}
    try:
        proc = start_container()
        cases = {
            "correct": [("x-whcms-internal", secret)],
            "missing": [],
            "empty": [("x-whcms-internal", "")],
            "wrong": [("x-whcms-internal", "wrong")],
            "prefix": [("x-whcms-internal", secret[:8])],
            "uppercase_name": [("X-WHCMS-INTERNAL", secret)],
            "leading_space": [("x-whcms-internal", " " + secret)],
            "trailing_space": [("x-whcms-internal", secret + " ")],
            "comma_correct_first": [("x-whcms-internal", secret + ",wrong")],
            "comma_correct_second": [("x-whcms-internal", "wrong," + secret)],
            "duplicate_wrong_then_correct": [("x-whcms-internal", "wrong"), ("x-whcms-internal", secret)],
            "duplicate_correct_then_wrong": [("x-whcms-internal", secret), ("x-whcms-internal", "wrong")],
            "array_style": [("x-whcms-internal[]", secret)],
            "underscore_name": [("x_whcms_internal", secret)],
            "folded_continuation": [(None, f"x-whcms-internal: wrong\r\n {secret}")],
            "nul_suffix": [("x-whcms-internal", secret + "\x00wrong")],
        }
        for label, headers in cases.items():
            got = raw_http(headers)
            result["tests"].append({"label": label, "headers": headers, **got})
        result["accepted_without_exact_single_secret"] = [
            t["label"]
            for t in result["tests"]
            if t["status"] == 200 and t["label"] not in {"correct", "uppercase_name", "leading_space", "trailing_space"}
        ]
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "accepted_without_exact_single_secret": result["accepted_without_exact_single_secret"],
        "statuses": {t["label"]: t["status"] for t in result["tests"]},
    }, indent=2))


if __name__ == "__main__":
    main()
