#!/usr/bin/env python3
import json
import os
from pathlib import Path
import struct
import subprocess

import whws_fragmentation_probe as frag


ATT = Path(__file__).resolve().parent
OUT = ATT / "whws_unmasked_rsv_probe"


def custom_frame(payload, opcode=1, fin=True, masked=True, rsv=0):
    data = payload.encode()
    first = (0x80 if fin else 0) | ((rsv & 0x7) << 4) | opcode
    maskbit = 0x80 if masked else 0
    if len(data) < 126:
        hdr = bytes([first, maskbit | len(data)])
    else:
        hdr = bytes([first, maskbit | 126]) + struct.pack("!H", len(data))
    if not masked:
        return hdr + data
    key = os.urandom(4)
    return hdr + key + bytes(b ^ key[i % 4] for i, b in enumerate(data))


def ws_exchange(label, frame_blobs):
    OUT.mkdir(exist_ok=True)
    hex_path = OUT / f"frames_{label}.hex"
    hex_path.write_text("\n".join(blob.hex() for blob in frame_blobs) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-05/whws_fragmentation_probe/sock/whws.sock "
        f"FRAMES_HEX=/work/solve/attempt-codex-05/whws_unmasked_rsv_probe/{hex_path.name} "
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
        process = '{"type":"process","name":"seed;printf UNMASKEDOK>&4;.png"}'
        cases = {
            "unmasked_process_unauth": [
                custom_frame(process, masked=False),
            ],
            "unmasked_auth_reader_then_text_process": [
                custom_frame(auth_reader, masked=False),
                custom_frame(process, masked=True),
            ],
            "text_auth_reader_then_unmasked_process": [
                custom_frame(auth_reader, masked=True),
                custom_frame(process, masked=False),
            ],
            "text_auth_admin_then_unmasked_process": [
                custom_frame(auth_admin, masked=True),
                custom_frame(process, masked=False),
            ],
            "rsv1_process_unauth": [
                custom_frame(process, masked=True, rsv=1),
            ],
            "rsv1_auth_reader_then_text_process": [
                custom_frame(auth_reader, masked=True, rsv=1),
                custom_frame(process, masked=True),
            ],
            "text_auth_admin_then_rsv1_process": [
                custom_frame(auth_admin, masked=True),
                custom_frame(process, masked=True, rsv=1),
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
        "process_ok": [t["label"] for t in result["tests"] if any('"process","ok":true' in x or "UNMASKEDOK" in x for x in t["recv"])],
        "not_allowed": [t["label"] for t in result["tests"] if any("not allowed" in x for x in t["recv"])],
        "client_errors": [t["label"] for t in result["tests"] if t["returncode"] != 0],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
