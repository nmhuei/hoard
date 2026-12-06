#!/usr/bin/env python3
"""Self-test the live RCE probe against a local vulnerable /api/load model.

The model is intentionally narrow: it verifies the first outer hex run as the
known-valid README sample, then unpickles the last outer hex run. That mirrors
one of the live parser-differential hypotheses and proves the saved live probe
will stop on a nonce-bearing accepted pickle instead of only on ideal responses.

Run this only in the sandbox. It intentionally unpickles generated payloads.
"""
from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import importlib.util
import json
import os
import pickle
import re
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORACLE_PATH = HERE / "live_logic_bypass_oracle.py"
OUT_ROOT = HERE / "local-oracle-selftest-output"
HEX_RUN_RE = re.compile(rb"[0-9a-fA-F]{80,}")


def load_logic_module():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE_PATH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


LOGIC = load_logic_module()
SAMPLE5 = LOGIC.SAMPLES[5]
SAMPLE5_INNER = (SAMPLE5["b64"] + SAMPLE5["digest"]).encode("ascii")
SAMPLE5_PICKLE = base64.b64decode(SAMPLE5["b64"])
SAMPLE5_STATE = pickle.loads(SAMPLE5_PICKLE)


def latest(pattern: str) -> Path:
    paths = sorted(HERE.glob(pattern))
    if not paths:
        raise SystemExit(f"no path matches {pattern}")
    return paths[-1]


def latest_nonce() -> str:
    try:
        summary = latest("rce-gadget-output/*/summary.json")
        data = json.loads(summary.read_text(encoding="utf-8"))
        nonce = data.get("nonce")
        if isinstance(nonce, str) and nonce:
            return nonce
    except Exception:
        pass
    return "CDX04_RCE_NONCE_20260705"


def json_bytes(obj: object) -> bytes:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True).encode("utf-8")


def extract_hex_runs(body: bytes) -> list[bytes]:
    runs = [m.group(0) for m in HEX_RUN_RE.finditer(body)]
    if runs:
        return runs
    return [body.strip()]


def decode_inner(hex_run: bytes) -> bytes:
    if len(hex_run) % 2:
        raise ValueError("odd-length outer hex")
    return binascii.unhexlify(hex_run)


def verify_first_run(body: bytes) -> tuple[bool, str]:
    try:
        first = extract_hex_runs(body)[0]
        inner = decode_inner(first)
    except Exception as exc:
        return False, f"bad outer hex: {type(exc).__name__}: {exc}"
    if inner == SAMPLE5_INNER:
        return True, "ok"
    if len(inner) < 64:
        return False, "bad digest"
    b64ish, digest = inner[:-64], inner[-64:]
    if b64ish == SAMPLE5["b64"].encode("ascii") and digest == SAMPLE5["digest"].encode("ascii"):
        return True, "ok"
    return False, "bad digest"


def load_last_run(body: bytes):
    runs = extract_hex_runs(body)
    inner = decode_inner(runs[-1])
    if len(inner) < 64:
        raise ValueError("inner too short")
    b64ish = inner[:-64]
    raw = base64.b64decode(b64ish, validate=False)
    return pickle.loads(raw)


class Handler(BaseHTTPRequestHandler):
    server_version = "Codex04Selftest/1.0"

    def log_message(self, fmt: str, *args) -> None:
        self.server.rows.append({"kind": "access", "message": fmt % args})

    def send_json(self, status: int, obj: object) -> None:
        body = json_bytes(obj)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Set-Cookie", "cc_session=selftest; Path=/")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/api/state":
            self.send_json(200, {"actionToken": "selftest-token", "cucumbers": 0, "upgrades": {}, "consumables": {}})
            return
        self.send_json(404, {"error": "not found"})

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", "0") or "0")
        body = self.rfile.read(length)
        if self.path != "/api/load":
            self.send_json(404, {"error": "not found"})
            return

        ok, reason = verify_first_run(body)
        if not ok:
            self.server.rows.append({"kind": "load", "sha256": hashlib.sha256(body).hexdigest(), "verified": False, "reason": reason})
            self.send_json(400, {"error": reason})
            return

        try:
            obj = load_last_run(body)
            self.server.rows.append({"kind": "load", "sha256": hashlib.sha256(body).hexdigest(), "verified": True, "loaded_type": type(obj).__name__})
            if isinstance(obj, dict):
                obj = dict(obj)
                obj.setdefault("actionToken", "selftest-token")
                self.send_json(200, obj)
            else:
                self.send_json(200, {"message": repr(obj), "actionToken": "selftest-token"})
        except Exception as exc:
            text = f"{type(exc).__name__}: {exc}"
            self.server.rows.append({"kind": "load", "sha256": hashlib.sha256(body).hexdigest(), "verified": True, "exception": text})
            self.send_json(500, {"error": text, "actionToken": "selftest-token"})


class SelftestServer(ThreadingHTTPServer):
    def __init__(self, addr):
        super().__init__(addr, Handler)
        self.rows: list[dict] = []


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="", help="manifest to test; defaults to latest hit escalation pack")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--marker", default="")
    args = parser.parse_args()

    manifest = Path(args.manifest) if args.manifest else latest("hit-escalation-payloads/*/manifest.json")
    if not manifest.is_absolute():
        manifest = HERE / manifest
    marker = args.marker or latest_nonce()
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)

    server = SelftestServer(("127.0.0.1", 0))
    host, port = server.server_address
    base = f"http://{host}:{port}/"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    cmd = [
        sys.executable,
        str(HERE / "live_rce_exfil_probe.py"),
        "--base",
        base,
        "--manifest",
        str(manifest.relative_to(HERE)),
        "--limit",
        str(args.limit),
        "--timeout",
        "5",
        "--marker",
        marker,
    ]
    try:
        proc = subprocess.run(cmd, cwd=str(HERE.parents[1]), text=True, capture_output=True, timeout=60)
    finally:
        server.shutdown()
        thread.join(timeout=5)
        server.server_close()

    (out_dir / "probe.stdout.txt").write_text(proc.stdout, encoding="utf-8", errors="replace")
    (out_dir / "probe.stderr.txt").write_text(proc.stderr, encoding="utf-8", errors="replace")
    (out_dir / "server-events.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in server.rows),
        encoding="utf-8",
    )
    summary = {
        "base": base,
        "cmd": cmd,
        "manifest": str(manifest.relative_to(HERE)),
        "marker": marker,
        "returncode": proc.returncode,
        "stdout_has_marker": marker in proc.stdout,
        "stdout_has_flag_marker": "NHNC{" in proc.stdout,
        "server_event_count": len(server.rows),
        "out_dir": str(out_dir.relative_to(HERE)),
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if proc.returncode == 0 and summary["stdout_has_marker"] else 1


if __name__ == "__main__":
    if not os.environ.get("CODEX04_ALLOW_LOCAL_PICKLE_SELFTEST"):
        print("Refusing to run pickle self-test without CODEX04_ALLOW_LOCAL_PICKLE_SELFTEST=1", file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(main())
