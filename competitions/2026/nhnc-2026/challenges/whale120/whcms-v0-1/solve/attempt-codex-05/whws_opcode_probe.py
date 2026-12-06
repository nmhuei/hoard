#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess

import whws_fragmentation_probe as frag


ATT = Path(__file__).resolve().parent
OUT = ATT / "whws_opcode_probe"


def ws_exchange(label, frame_blobs):
    OUT.mkdir(exist_ok=True)
    hex_path = OUT / f"frames_{label}.hex"
    hex_path.write_text("\n".join(blob.hex() for blob in frame_blobs) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_fragmentation_probe/sock/whws.sock "
        f"FRAMES_HEX=/work/solve/attempt-codex-05/whws_opcode_probe/{hex_path.name} "
        "perl /work/solve/attempt-codex-05/inner_ws_raw_frame_client.pl"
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
        if ev.get("kind") == "handshake":
            rec["handshake"] = ev.get("value", "")
    return rec


def main():
    frag.reset_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = frag.start_container()
        reader = frag.signer_token("reader", "member")
        admin = frag.signer_token("whale", "admin")
        auth_reader = json.dumps({"type": "auth", "token": reader}, separators=(",", ":"))
        auth_admin = json.dumps({"type": "auth", "token": admin}, separators=(",", ":"))
        process = '{"type":"process","name":"seed;printf OPCODEOK>&4;.png"}'
        cases = {
            "binary_auth_reader_then_text_process": [
                frag.make_frame(auth_reader, opcode=2),
                frag.make_frame(process, opcode=1),
            ],
            "text_auth_reader_then_binary_process": [
                frag.make_frame(auth_reader, opcode=1),
                frag.make_frame(process, opcode=2),
            ],
            "ping_auth_reader_then_text_process": [
                frag.make_frame(auth_reader, opcode=9),
                frag.make_frame(process, opcode=1),
            ],
            "text_auth_reader_then_ping_process": [
                frag.make_frame(auth_reader, opcode=1),
                frag.make_frame(process, opcode=9),
            ],
            "pong_process_unauth": [
                frag.make_frame(process, opcode=10),
            ],
            "close_process_unauth": [
                frag.make_frame(process, opcode=8),
            ],
            "binary_admin_then_binary_process": [
                frag.make_frame(auth_admin, opcode=2),
                frag.make_frame(process, opcode=2),
            ],
            "text_admin_then_binary_process": [
                frag.make_frame(auth_admin, opcode=1),
                frag.make_frame(process, opcode=2),
            ],
        }
        for label, frames in cases.items():
            result["tests"].append(ws_exchange(label, frames))
    finally:
        frag.run(["docker", "rm", "-f", frag.NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "test_count": len(result["tests"]),
        "auth_ok": [t["label"] for t in result["tests"] if any('"auth","ok":true' in x for x in t["recv"])],
        "process_ok": [t["label"] for t in result["tests"] if any('"process","ok":true' in x or "OPCODEOK" in x for x in t["recv"])],
        "not_allowed": [t["label"] for t in result["tests"] if any("not allowed" in x for x in t["recv"])],
        "connect_or_client_errors": [t["label"] for t in result["tests"] if t["returncode"] != 0],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
