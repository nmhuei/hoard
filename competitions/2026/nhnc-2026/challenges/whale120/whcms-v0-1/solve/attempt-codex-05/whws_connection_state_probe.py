#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import time

import whws_auth_frame_confusion as base


ATT = Path(__file__).resolve().parent
base.OUT = ATT / "whws_connection_state_probe"
base.RUNTIME = base.OUT / "runtime"
base.SOCKDIR = base.OUT / "sock"
base.NAME = "whcms-codex05-state-probe"


def start_container():
    base.run(["docker", "rm", "-f", base.NAME])
    sh = f"""
set -eu
cp /work/solve/attempt-codex-03/whws_inner/whws_inner.elf /tmp/whws_inner
chmod 755 /tmp/whws_inner
rm -f /work/solve/attempt-codex-05/whws_connection_state_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-05/whws_connection_state_probe/signer.stdout 2> /work/solve/attempt-codex-05/whws_connection_state_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-05/whws_connection_state_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-05/whws_connection_state_probe/inner.stdout 2> /work/solve/attempt-codex-05/whws_connection_state_probe/inner.stderr &
sleep 300
""".strip()
    cmd = [
        "docker", "run", "--name", base.NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{base.CHAL}:/work",
        "-v", f"{base.RUNTIME / 'data'}:/app/data",
        "-v", f"{base.RUNTIME / 'config'}:/app/config",
        "-v", f"{base.RUNTIME / 'logs'}:/app/logs",
        "-v", f"{base.RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{base.RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash",
        base.IMAGE,
        "-lc",
        sh,
    ]
    proc = subprocess.Popen(cmd, stdout=(base.OUT / "docker.stdout").open("wb"), stderr=(base.OUT / "docker.stderr").open("wb"))
    for _ in range(100):
        if proc.poll() is not None:
            raise RuntimeError("container exited before socket")
        if (base.SOCKDIR / "whws.sock").exists():
            return proc
        time.sleep(0.2)
    raise RuntimeError("socket not ready")


def ws_try(label, raw_frames):
    frames_path = base.OUT / f"frames_{label}.jsonl"
    frames_path.write_text("\n".join(raw_frames) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_connection_state_probe/sock/whws.sock "
        f"FRAMES_JSONL=/work/solve/attempt-codex-05/whws_connection_state_probe/{frames_path.name} "
        "perl /work/solve/attempt-codex-03/inner_ws_client.pl"
    )
    got = base.run(["docker", "exec", base.NAME, "/bin/bash", "-lc", sh])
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
    base.reset_runtime()
    proc = None
    result = {"steps": []}
    try:
        proc = start_container()
        admin = base.signer_token("whale", "admin")
        reader = base.signer_token("reader", "member")
        process = '{"type":"process","name":"seed;printf STATELEAK>&4;.png"}'
        tests = [
            ("baseline_unauth_process", [process]),
            ("admin_auth_only_connection", ['{"type":"auth","token":%s}' % json.dumps(admin)]),
            ("after_admin_unauth_process_new_connection", [process]),
            ("reader_auth_only_connection", ['{"type":"auth","token":%s}' % json.dumps(reader)]),
            ("after_reader_unauth_process_new_connection", [process]),
            ("reader_then_process_same_connection", ['{"type":"auth","token":%s}' % json.dumps(reader), process]),
            ("admin_then_process_same_connection", ['{"type":"auth","token":%s}' % json.dumps(admin), process]),
            ("after_admin_process_unauth_new_connection", [process]),
        ]
        for label, frames in tests:
            result["steps"].append(ws_try(label, frames))
        result["process_ok"] = [s["label"] for s in result["steps"] if any('"process","ok":true' in x for x in s["recv"])]
        result["auth_ok"] = [s["label"] for s in result["steps"] if any('"auth","ok":true' in x for x in s["recv"])]
    finally:
        base.run(["docker", "rm", "-f", base.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    base.OUT.mkdir(exist_ok=True)
    (base.OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {"auth_ok": result.get("auth_ok", []), "process_ok": result.get("process_ok", [])}
    (base.OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
