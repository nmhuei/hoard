#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "whws_json_parser_fuzz"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex03-json-fuzz"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def copy_runtime():
    if OUT.exists():
        shutil.rmtree(OUT)
    for sub in ["config", "run", "uploads"]:
        (RUNTIME / sub).mkdir(parents=True, exist_ok=True)
    SOCKDIR.mkdir(parents=True, exist_ok=True)
    src = ATTEMPT / "docker_runtime_samples" / "run-0"
    for rel in ["config/uov_public.bin", "config/uov_meta.json", "run/uov_private.json", "run/signer_secret"]:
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
rm -f /work/solve/attempt-codex-03/whws_json_parser_fuzz/sock/whws.sock
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-03/whws_json_parser_fuzz/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-03/whws_json_parser_fuzz/inner.stdout 2> /work/solve/attempt-codex-03/whws_json_parser_fuzz/inner.stderr &
sleep 300
""".strip()
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'config'}:/app/config",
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


def ws_raw(label, raw_frames):
    frames_path = OUT / f"frames_{label}.jsonl"
    frames_path.write_text("\n".join(raw_frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-03/whws_json_parser_fuzz/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-03/whws_json_parser_fuzz/{frames_path.name} "
        "perl /work/solve/attempt-codex-03/inner_ws_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh])
    events, recv = [], []
    for line in got.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            ev = {"kind": "raw", "value": line}
        events.append(ev)
        if ev.get("kind") == "recv":
            recv.append(ev.get("value"))
    ps = run(["docker", "exec", NAME, "/bin/bash", "-lc", "pgrep -a whws_inner || pgrep -a whws || true"])
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "recv": recv, "events": events, "server_ps": ps.stdout}


def main():
    copy_runtime()
    proc = None
    result = {"tests": []}
    inj = "jsonfuzz;printf JSONFUZZ>&4;.png"
    long_name = "A" * 900 + ";printf LONG>&4;.png"
    cases = {
        "baseline_process": [json.dumps({"type": "process", "name": inj}, separators=(",", ":"))],
        "type_number_4": ['{"type":4,"name":"%s"}' % inj],
        "type_bool_true": ['{"type":true,"name":"%s"}' % inj],
        "type_array_process": ['{"type":["process"],"name":"%s"}' % inj],
        "type_object_process": ['{"type":{"toString":"process"},"name":"%s"}' % inj],
        "duplicate_type_message_then_process": ['{"type":"message","type":"process","name":"%s","text":"hi"}' % inj],
        "duplicate_type_process_then_message": ['{"type":"process","type":"message","name":"%s","text":"hi"}' % inj],
        "auth_with_user_role_no_token": ['{"type":"auth","username":"whale","role":"admin","exp":"4102444800"}', '{"type":"process","name":"%s"}' % inj],
        "auth_token_object": ['{"type":"auth","token":{"username":"whale","role":"admin"}}', '{"type":"process","name":"%s"}' % inj],
        "auth_token_array": ['{"type":"auth","token":["x"]}', '{"type":"process","name":"%s"}' % inj],
        "process_with_user_role": ['{"type":"process","username":"whale","role":"admin","name":"%s"}' % inj],
        "process_name_number": ['{"type":"process","name":1234}'],
        "process_name_array": ['{"type":"process","name":["%s"]}' % inj],
        "process_long_name": [json.dumps({"type": "process", "name": long_name}, separators=(",", ":"))],
        "malformed_json": ['{"type":"process","name":"%s"' % inj],
        "empty_object": ['{}'],
        "null": ['null'],
    }
    try:
        proc = start_container()
        for label, frames in cases.items():
            result["tests"].append(ws_raw(label, frames))
        result["interesting"] = [
            t for t in result["tests"]
            if any("ok\":true" in p or "process\",\"ok\":true" in p or "auth\",\"ok\":true" in p for p in t["recv"])
            or not t.get("server_ps")
        ]
        result["inner_stderr"] = (OUT / "inner.stderr").read_text(errors="replace") if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    (OUT / "result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({
        "test_count": len(result["tests"]),
        "interesting_labels": [t["label"] for t in result.get("interesting", [])],
        "recv_by_label": {t["label"]: t["recv"] for t in result["tests"]},
        "inner_stderr_tail": result.get("inner_stderr", "")[-1000:],
    }, indent=2))


if __name__ == "__main__":
    main()
