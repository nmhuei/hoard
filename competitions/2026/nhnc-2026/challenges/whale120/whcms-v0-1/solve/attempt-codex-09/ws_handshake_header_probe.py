#!/usr/bin/env python3
from __future__ import annotations

import base64
import importlib.util
import json
import os
import re
import socket
import subprocess
import time
from pathlib import Path


CHAL = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
OUT = ATTEMPT / "ws_handshake_header_probe"
BASE_PATH = ATTEMPT / "raw_upgrade_proxy_probe.py"
SANDBOX_BOX = Path("/Users/jeromequeck/CTF/sandbox/box")
INNER = CHAL / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"
LOCAL_FLAG = "NHNC{WS_HEADER_LOCAL_FLAG}"


STATIC_HELPER = r'''#!/usr/bin/env python3
from __future__ import annotations
import json
import re
import subprocess
from pathlib import Path

ROOT = Path("/work")
OUT = ROOT / "solve" / "attempt-codex-09" / "ws_handshake_header_probe"
INNER = ROOT / "solve" / "attempt-codex-03" / "whws_inner" / "whws_inner.elf"

def run(cmd, timeout=90):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rabin = run(["rabin2", "-zzj", str(INNER)], timeout=90)
    (OUT / "rabin2_zzj.stdout").write_text(rabin.stdout)
    (OUT / "rabin2_zzj.stderr").write_text(rabin.stderr)
    try:
        raw = json.loads(rabin.stdout)
        strings = raw.get("strings", raw if isinstance(raw, list) else [])
    except Exception as exc:
        strings = []
        raw = {"parse_error": repr(exc)}
    terms = re.compile(r"(websocket|sec-|upgrade|connection|http|host|origin|protocol|version|key|cookie|authorization|x-|get |\\r\\n|ready|auth|required|process|message)", re.I)
    hits = []
    for row in strings:
        s = str(row.get("string", row.get("name", "")))
        if terms.search(s):
            hits.append({"vaddr": row.get("vaddr") or row.get("paddr"), "paddr": row.get("paddr"), "size": row.get("size"), "string": s})
    xrefs = []
    for hit in hits[:80]:
        addr = hit.get("vaddr")
        if addr is None:
            continue
        r2 = run(["r2", "-q", "-A", "-c", f"axt @ {addr}", "-c", "q", str(INNER)], timeout=45)
        xrefs.append({"string": hit["string"], "addr": addr, "stdout": r2.stdout, "stderr": r2.stderr})
    focus = run([
        "r2", "-q", "-A",
        "-c", "pdf @ 0x4150",
        "-c", "q",
        str(INNER),
    ], timeout=90)
    (OUT / "fcn_4150.pdf.txt").write_text(focus.stdout)
    (OUT / "fcn_4150.pdf.stderr").write_text(focus.stderr)
    report = {
        "rabin_rc": rabin.returncode,
        "strings_total": len(strings),
        "header_like_hits": hits,
        "xrefs": xrefs,
        "focus_terms": {
            term: focus.stdout.lower().count(term)
            for term in ["sec-websocket", "upgrade", "connection", "authorization", "cookie", "protocol", "origin", "readflag", "flag.txt", "process", "message", "auth required"]
        },
    }
    (OUT / "static_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"strings_total": len(strings), "hit_count": len(hits), "focus_terms": report["focus_terms"]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
'''


def docker_env() -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("DOCKER_HOST", f"unix://{Path.home()}/.colima/default/docker.sock")
    return env


def run(cmd: list[str], timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=docker_env(), timeout=timeout)


def load_base():
    spec = importlib.util.spec_from_file_location("raw_upgrade_proxy_probe_base_headers", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load base harness")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.OUT = OUT
    mod.RUNTIME = OUT / "runtime"
    mod.SOCK = OUT / "sock" / "whws.sock"
    mod.NAME = "whcms-codex09-ws-header"
    return mod


def ws_frame(payload: bytes) -> bytes:
    mask = b"HDR!"
    first = bytes([0x81])
    n = len(payload)
    if n < 126:
        hdr = first + bytes([0x80 | n])
    elif n < 65536:
        hdr = first + bytes([0x80 | 126]) + n.to_bytes(2, "big")
    else:
        hdr = first + bytes([0x80 | 127]) + n.to_bytes(8, "big")
    return hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))


def read_available(sock: socket.socket, seconds: float = 0.9) -> bytes:
    sock.setblocking(False)
    deadline = time.time() + seconds
    chunks = []
    while time.time() < deadline:
        try:
            b = sock.recv(8192)
            if not b:
                break
            chunks.append(b)
        except BlockingIOError:
            time.sleep(0.03)
        except OSError:
            break
    sock.setblocking(True)
    return b"".join(chunks)


def handshake_case(port: int, label: str, extra_headers: list[tuple[str, str]], path: str, after: bytes) -> dict:
    key = base64.b64encode(os.urandom(16)).decode()
    lines = [
        f"GET {path} HTTP/1.1",
        "Host: 127.0.0.1",
        "Connection: keep-alive, Upgrade",
        "Upgrade: websocket",
        f"Sec-WebSocket-Key: {key}",
        "Sec-WebSocket-Version: 13",
    ]
    for k, v in extra_headers:
        lines.append(f"{k}: {v}")
    req = ("\r\n".join(lines) + "\r\n\r\n").encode("utf-8", "replace")
    raw = b""
    error = ""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=4.0) as sock:
            sock.sendall(req)
            raw = read_available(sock, 0.45)
            if after:
                sock.sendall(after)
                raw += read_available(sock, 0.8)
    except OSError as exc:
        error = repr(exc)
    text = raw[:1600].decode("utf-8", "replace")
    headers, _, body = raw.partition(b"\r\n\r\n")
    return {
        "label": label,
        "path": path,
        "extra_headers": extra_headers,
        "request_len": len(req),
        "after_len": len(after),
        "error": error,
        "raw_len": len(raw),
        "response_headers": headers[:1200].decode("utf-8", "replace"),
        "body_prefix": body[:800].decode("utf-8", "replace"),
        "raw_hex_prefix": raw[:800].hex(),
        "has_101": b" 101 " in raw or b"101 Switching" in raw,
        "has_protocol_echo": b"Sec-WebSocket-Protocol" in raw,
        "has_ready": b'"type":"ready"' in raw or b'"type": "ready"' in raw,
        "has_auth_required": b"auth required" in raw,
        "has_not_allowed": b"not allowed" in raw,
        "has_unknown_type": b"unknown type" in raw,
        "has_process_ok": b'"type":"process","ok":true' in raw or b'"type": "process", "ok": true' in raw,
        "has_flag": b"NHNC{" in raw or LOCAL_FLAG.encode() in raw,
        "text_prefix": text,
    }


def run_static() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    helper = OUT / "static_helper.py"
    helper.write_text(STATIC_HELPER)
    proc = run([str(SANDBOX_BOX), str(CHAL), "python3", str(Path("/work") / helper.relative_to(CHAL))], timeout=180)
    (OUT / "static_helper.stdout").write_text(proc.stdout)
    (OUT / "static_helper.stderr").write_text(proc.stderr)
    path = OUT / "static_report.json"
    data = json.loads(path.read_text()) if path.exists() else {"missing_static_report": True}
    data["helper_returncode"] = proc.returncode
    data["helper_stderr_tail"] = proc.stderr[-2000:]
    return data


def main() -> int:
    base = load_base()
    base.prepare()
    static = run_static()
    for p in [base.RUNTIME / "data", base.RUNTIME / "config", base.RUNTIME / "logs", base.RUNTIME / "uploads", base.RUNTIME / "run", base.SOCK.parent]:
        p.mkdir(parents=True, exist_ok=True)
    port = base.free_port()
    proc = base.start_stack(port)
    nonce = f"codex09hdr{int(time.time())}"
    process_payload = ws_frame(json.dumps({"type": "process", "name": nonce, "folder": nonce}, separators=(",", ":")).encode())
    message_payload = ws_frame(json.dumps({"type": "message", "text": nonce}, separators=(",", ":")).encode())
    raw_process = json.dumps({"type": "process", "name": nonce, "folder": nonce}, separators=(",", ":")).encode() + b"\n"
    cases = [
        ("control-process-frame", [], "/ws", process_payload),
        ("control-message-frame", [], "/ws", message_payload),
        ("subprotocol-process", [("Sec-WebSocket-Protocol", "process")], "/ws", b""),
        ("subprotocol-json-process", [("Sec-WebSocket-Protocol", json.dumps({"type": "process", "name": nonce}))], "/ws", b""),
        ("subprotocol-readflag", [("Sec-WebSocket-Protocol", f"chat, /readflag, {nonce}")], "/ws", process_payload),
        ("authorization-process", [("Authorization", f"Bearer process {nonce} /readflag")], "/ws", process_payload),
        ("cookie-process", [("Cookie", f"sid=none; type=process; path=/flag.txt; nonce={nonce}")], "/ws", process_payload),
        ("x-whcms-type", [("X-WhCMS-Type", "process"), ("X-WhCMS-Command", f"/readflag {nonce}")], "/ws", b""),
        ("origin-flag", [("Origin", f"http://127.0.0.1/{nonce}/flag.txt")], "/ws", process_payload),
        ("duplicate-key-command", [("Sec-WebSocket-Key", base64.b64encode(f"/readflag-{nonce}".encode()).decode())], "/ws", process_payload),
        ("path-with-header-proto", [("Sec-WebSocket-Protocol", "process")], f"/ws#process-{nonce}", process_payload),
        ("absolute-uri-header", [("Sec-WebSocket-Protocol", f"/readflag,{nonce}")], f"http://127.0.0.1/ws?via=absolute&nonce={nonce}", process_payload),
        ("raw-json-after-header", [("Sec-WebSocket-Protocol", "raw")], "/ws", raw_process),
    ]
    rows = []
    try:
        base.wait_ready(proc, port)
        rows = [handshake_case(port, label, headers, path, after) for label, headers, path, after in cases]
    finally:
        base.run(["docker", "rm", "-f", base.NAME], timeout=20)
        try:
            proc.wait(timeout=10)
        except Exception:
            proc.kill()
    interesting = [
        r for r in rows
        if r["has_flag"] or r["has_process_ok"] or r["has_protocol_echo"] or r["has_unknown_type"] or not (r["has_ready"] or r["has_not_allowed"] or r["has_auth_required"] or r["has_101"])
    ]
    summary = {
        "nonce": nonce,
        "static": {
            "helper_returncode": static.get("helper_returncode"),
            "strings_total": static.get("strings_total"),
            "header_like_hit_count": len(static.get("header_like_hits", [])),
            "header_like_hits": static.get("header_like_hits", [])[:30],
            "focus_terms": static.get("focus_terms"),
        },
        "case_count": len(rows),
        "flag_labels": [r["label"] for r in rows if r["has_flag"]],
        "process_ok_labels": [r["label"] for r in rows if r["has_process_ok"]],
        "protocol_echo_labels": [r["label"] for r in rows if r["has_protocol_echo"]],
        "unknown_type_labels": [r["label"] for r in rows if r["has_unknown_type"]],
        "not_allowed_labels": [r["label"] for r in rows if r["has_not_allowed"]],
        "auth_required_labels": [r["label"] for r in rows if r["has_auth_required"]],
        "interesting": [
            {
                "label": r["label"],
                "path": r["path"],
                "extra_headers": r["extra_headers"],
                "error": r["error"],
                "raw_len": r["raw_len"],
                "response_headers": r["response_headers"],
                "body_prefix": r["body_prefix"][:300],
                "has_101": r["has_101"],
                "has_ready": r["has_ready"],
                "has_not_allowed": r["has_not_allowed"],
                "has_auth_required": r["has_auth_required"],
                "has_process_ok": r["has_process_ok"],
                "has_flag": r["has_flag"],
                "has_protocol_echo": r["has_protocol_echo"],
                "has_unknown_type": r["has_unknown_type"],
            }
            for r in interesting
        ],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps({"summary": summary, "static": static, "rows": rows}, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
