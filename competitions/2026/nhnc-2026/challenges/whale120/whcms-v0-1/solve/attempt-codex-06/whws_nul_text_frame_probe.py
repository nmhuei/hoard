#!/usr/bin/env python3
import json
import os
from pathlib import Path
import shutil
import subprocess
import time


ATT = Path(__file__).resolve().parent
CHAL = ATT.parents[1]
OUT = ATT / "nul_text_frame_probe"
RUNTIME = OUT / "runtime"
SOCKDIR = OUT / "sock"
SOCK = SOCKDIR / "whws.sock"
IMAGE = "whcms-codex03-init:latest"
NAME = "whcms-codex06-nul-text"


def run(cmd, **kwargs):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


def chmod_tree(root):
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
    seeded = RUNTIME / "uploads" / "whale" / "nul;printf NULFRAME>&4;.png"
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
rm -f /work/solve/attempt-codex-06/nul_text_frame_probe/sock/whws.sock
gosu whcms /app/bin/whcms-signer > /work/solve/attempt-codex-06/nul_text_frame_probe/signer.stdout 2> /work/solve/attempt-codex-06/nul_text_frame_probe/signer.stderr &
PUBLIC_KEY_PATH=/app/config/uov_public.bin WS_SOCKET_PATH=/work/solve/attempt-codex-06/nul_text_frame_probe/sock/whws.sock gosu whcms /tmp/whws_inner > /work/solve/attempt-codex-06/nul_text_frame_probe/inner.stdout 2> /work/solve/attempt-codex-06/nul_text_frame_probe/inner.stderr &
echo $! > /work/solve/attempt-codex-06/nul_text_frame_probe/inner.pid
sleep 900
""".strip()
    cmd = [
        "docker", "run", "--name", NAME, "--rm", "--platform", "linux/amd64",
        "-v", f"{CHAL}:/work",
        "-v", f"{RUNTIME / 'data'}:/app/data",
        "-v", f"{RUNTIME / 'config'}:/app/config",
        "-v", f"{RUNTIME / 'logs'}:/app/logs",
        "-v", f"{RUNTIME / 'uploads'}:/app/uploads",
        "-v", f"{RUNTIME / 'run'}:/run/whcms",
        "--entrypoint", "/bin/bash", IMAGE, "-lc", sh,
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
    for _ in range(30):
        got = subprocess.run(["docker", "exec", "-i", NAME, "/bin/bash", "-lc", sh], input=req, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
        raw = got.stdout.decode("utf-8", "replace")
        if raw.startswith("HTTP/") and "\r\n\r\n" in raw:
            return json.loads(raw.partition("\r\n\r\n")[2])["token"]
        time.sleep(0.2)
    raise RuntimeError("signer did not respond")


def masked_text(payload: bytes) -> bytes:
    mask = b"NuL0"
    n = len(payload)
    if n < 126:
        hdr = bytes([0x81, 0x80 | n])
    else:
        hdr = bytes([0x81, 0x80 | 126, (n >> 8) & 0xFF, n & 0xFF])
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    return hdr + mask + masked


def decode_server_frames(hex_chunks):
    out = []
    for hx in hex_chunks:
        data = bytes.fromhex(hx)
        i = 0
        while i + 2 <= len(data):
            b1, b2 = data[i], data[i + 1]
            i += 2
            ln = b2 & 0x7F
            if ln == 126:
                if i + 2 > len(data):
                    break
                ln = int.from_bytes(data[i:i + 2], "big")
                i += 2
            elif ln == 127:
                if i + 8 > len(data):
                    break
                ln = int.from_bytes(data[i:i + 8], "big")
                i += 8
            if b2 & 0x80:
                mask = data[i:i + 4]
                i += 4
            else:
                mask = b""
            payload = data[i:i + ln]
            i += ln
            if mask:
                payload = bytes(b ^ mask[j % 4] for j, b in enumerate(payload))
            out.append({"opcode": b1 & 0x0F, "payload": payload.decode("utf-8", "replace")})
    return out


def raw_sequence(label, payloads):
    frames_hex = OUT / f"frames_{label}.hex"
    frames_hex.write_text("\n".join(masked_text(p).hex() for p in payloads) + "\n")
    sh = (
        "SOCK_PATH=/work/solve/attempt-codex-06/nul_text_frame_probe/sock/whws.sock "
        f"FRAMES_HEX=/work/solve/attempt-codex-06/nul_text_frame_probe/{frames_hex.name} "
        "perl /work/solve/attempt-codex-06/raw_frame_mutation_fuzzer/raw_frame_client.pl"
    )
    got = run(["docker", "exec", NAME, "/bin/bash", "-lc", sh], timeout=12)
    events = []
    recv_hex = []
    for line in got.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            ev = {"kind": "raw", "value": line}
        if ev.get("kind") in ("initial", "recv"):
            recv_hex.append(ev.get("hex", ""))
        events.append(ev)
    return {"label": label, "returncode": got.returncode, "stderr": got.stderr, "events": events, "decoded_recv": decode_server_frames(recv_hex)}


def main():
    reset_runtime()
    proc = None
    result = {"tests": []}
    try:
        proc = start_container()
        member = signer_token("reader", "member")
        admin = signer_token("whale", "admin")
        proc_name = "nul;printf NULFRAME>&4;.png"
        process = json.dumps({"type": "process", "name": proc_name}, separators=(",", ":")).encode()
        member_auth = json.dumps({"type": "auth", "token": member}, separators=(",", ":")).encode()
        admin_auth = json.dumps({"type": "auth", "token": admin}, separators=(",", ":")).encode()
        cases = {
            "nul_prefix_process": [b"\x00" + process],
            "process_then_nul_junk": [process + b"\x00" + b'{"type":"auth","token":"ignored"}'],
            "process_type_nul_then_name": [b'{"type":"process"\x00,"name":"' + proc_name.encode() + b'"}'],
            "member_auth_nul_process_same_frame": [member_auth + b"\x00" + process, process],
            "process_nul_admin_auth_same_frame": [process + b"\x00" + admin_auth, process],
            "admin_auth_nul_process_same_frame": [admin_auth + b"\x00" + process],
            "type_auth_nul_process_with_member": [b'{"type":"auth\x00process","token":"' + member.encode() + b'"}', process],
            "type_process_nul_auth": [b'{"type":"process\x00auth","token":"' + admin.encode() + b'","name":"' + proc_name.encode() + b'"}'],
        }
        for label, payloads in cases.items():
            result["tests"].append(raw_sequence(label, payloads))
        result["process_ok"] = [
            t["label"]
            for t in result["tests"]
            if any('"process","ok":true' in r["payload"] or "NULFRAME" in r["payload"] for r in t["decoded_recv"])
        ]
        result["auth_ok"] = [
            t["label"]
            for t in result["tests"]
            if any('"auth","ok":true' in r["payload"] for r in t["decoded_recv"])
        ]
        result["recv_by_label"] = {t["label"]: [r["payload"] for r in t["decoded_recv"]] for t in result["tests"]}
        result["inner_stderr_tail"] = (OUT / "inner.stderr").read_text(errors="replace")[-2000:] if (OUT / "inner.stderr").exists() else ""
    finally:
        run(["docker", "rm", "-f", NAME])
        if proc and proc.poll() is None:
            proc.kill()
    OUT.mkdir(exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        "test_count": len(result["tests"]),
        "auth_ok": result.get("auth_ok", []),
        "process_ok": result.get("process_ok", []),
        "recv_by_label": result.get("recv_by_label", {}),
        "inner_stderr_tail": result.get("inner_stderr_tail", ""),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
