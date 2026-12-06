#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess

import whws_fragmentation_probe as frag


ATT = Path(__file__).resolve().parent
OUT = ATT / "whws_early_data_probe"


def early_exchange(label, frame_blobs):
    OUT.mkdir(exist_ok=True)
    hex_path = OUT / f"frames_{label}.hex"
    hex_path.write_text("\n".join(blob.hex() for blob in frame_blobs) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_fragmentation_probe/sock/whws.sock "
        f"FRAMES_HEX=/work/solve/attempt-codex-05/whws_early_data_probe/{hex_path.name} "
        "perl /work/solve/attempt-codex-05/inner_ws_early_frame_client.pl"
    )
    got = subprocess.run(
        ["docker", "exec", frag.NAME, "/bin/bash", "-lc", sh],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        errors="replace",
    )
    rec = {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": [], "recv": []}
    for line in got.stdout.splitlines():
        try:
            ev = json.loads(line)
        except Exception:
            ev = {"kind": "raw", "value": line}
        rec["events"].append(ev)
        if ev.get("kind") == "recv":
            rec["recv"].append(ev.get("value", ""))
    return rec


def main():
    frag.reset_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = frag.start_container()
        reader = frag.signer_token("reader", "member")
        reader_admin = frag.signer_token("reader", "admin")
        admin = frag.signer_token("whale", "admin")
        auth_reader = json.dumps({"type": "auth", "token": reader}, separators=(",", ":"))
        auth_reader_admin = json.dumps({"type": "auth", "token": reader_admin}, separators=(",", ":"))
        auth_admin = json.dumps({"type": "auth", "token": admin}, separators=(",", ":"))
        process = '{"type":"process","name":"seed;printf EARLYOK>&4;.png"}'
        cases = {
            "early_unauth_process": [frag.make_frame(process)],
            "early_reader_auth_then_process": [frag.make_frame(auth_reader), frag.make_frame(process)],
            "early_reader_admin_auth_then_process": [frag.make_frame(auth_reader_admin), frag.make_frame(process)],
            "early_admin_auth_then_process": [frag.make_frame(auth_admin), frag.make_frame(process)],
            "early_process_then_reader_auth": [frag.make_frame(process), frag.make_frame(auth_reader)],
        }
        for label, frames in cases.items():
            result["tests"].append(early_exchange(label, frames))
    finally:
        frag.run(["docker", "rm", "-f", frag.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "test_count": len(result["tests"]),
        "auth_ok": [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])],
        "process_ok": [t["label"] for t in result["tests"] if any('"process","ok":true' in x or "EARLYOK" in x for x in t["recv"])],
        "not_allowed": [t["label"] for t in result["tests"] if any("not allowed" in x for x in t["recv"])],
        "client_errors": [t["label"] for t in result["tests"] if t["returncode"] != 0],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
