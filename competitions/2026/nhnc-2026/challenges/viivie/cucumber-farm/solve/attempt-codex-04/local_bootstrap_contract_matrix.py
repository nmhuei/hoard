#!/usr/bin/env python3
"""Exercise live client bootstrap against local action-token contract variants."""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ORACLE_PATH = HERE / "live_logic_bypass_oracle.py"
OUT_ROOT = HERE / "bootstrap-contract-output"
TOKEN = "matrix-token"


def load_oracle():
    spec = importlib.util.spec_from_file_location("live_logic_bypass_oracle", ORACLE_PATH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


ORACLE = load_oracle()


VARIANTS: dict[str, dict[str, Any]] = {
    "json_actionToken": {"json": {"cucumbers": 1, "actionToken": TOKEN}},
    "json_action_token": {"json": {"cucumbers": 1, "action_token": TOKEN}},
    "json_token": {"json": {"cucumbers": 1, "token": TOKEN}},
    "json_csrfToken": {"json": {"cucumbers": 1, "csrfToken": TOKEN}},
    "nested_state_actionToken": {"json": {"state": {"cucumbers": 1}, "actionToken": TOKEN}},
    "header_x_action_token": {"json": {"cucumbers": 1}, "headers": {"X-Action-Token": TOKEN}},
    "header_lowercase": {"json": {"cucumbers": 1}, "headers": {"x-action-token": TOKEN}},
}


def json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True).encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    server_version = "Codex04BootstrapMatrix/1.0"

    def log_message(self, fmt: str, *args) -> None:
        self.server.rows.append({"kind": "access", "message": fmt % args})

    def send_json(self, status: int, obj: Any, extra_headers: dict[str, str] | None = None) -> None:
        body = json_bytes(obj)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Set-Cookie", "cc_session=bootstrap; Path=/")
        for key, value in (extra_headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path != "/api/state":
            self.send_json(404, {"error": "not found"})
            return
        cfg = self.server.variant_config
        self.send_json(200, cfg["json"], cfg.get("headers"))

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", "0") or "0")
        body = self.rfile.read(length)
        got = self.headers.get("X-Action-Token", "")
        ok = got == TOKEN
        self.server.rows.append({"kind": "load", "ok": ok, "got_token": got, "body_len": len(body)})
        if self.path != "/api/load":
            self.send_json(404, {"error": "not found"})
            return
        if not ok:
            self.send_json(403, {"error": "bad token", "got": got})
            return
        self.send_json(200, {"message": "load accepted", "actionToken": TOKEN})


class MatrixServer(ThreadingHTTPServer):
    def __init__(self, addr, variant_name: str):
        super().__init__(addr, Handler)
        self.variant_name = variant_name
        self.variant_config = VARIANTS[variant_name]
        self.rows: list[dict[str, Any]] = []


def run_one(name: str, out_dir: Path, timeout: float) -> dict[str, Any]:
    server = MatrixServer(("127.0.0.1", 0), name)
    host, port = server.server_address
    base = f"http://{host}:{port}/"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    run_dir = out_dir / name
    run_dir.mkdir(parents=True, exist_ok=True)
    client = ORACLE.Client(base, run_dir, timeout)
    rec: dict[str, Any] = {"variant": name, "base": base}
    try:
        state_rec = client.state()
        load_rec, _ = client.load_once(ORACLE.sample_body(ORACLE.SAMPLES[5]), f"{name}-load")
        rec.update(
            {
                "state_ok": True,
                "state_status": state_rec.get("status"),
                "action_token": client.action_token,
                "load_status": load_rec.get("status"),
                "load_json": load_rec.get("json"),
            }
        )
    except Exception as exc:
        rec.update(
            {
                "state_ok": False,
                "error": f"{type(exc).__name__}: {exc}",
                "action_token": client.action_token,
            }
        )
    finally:
        server.shutdown()
        thread.join(timeout=2)
    rec["server_rows"] = server.rows
    return rec


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=float, default=4.0)
    args = parser.parse_args()
    out_dir = OUT_ROOT / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = [run_one(name, out_dir, args.timeout) for name in VARIANTS]
    summary = {
        "variant_count": len(rows),
        "state_ok_count": sum(1 for row in rows if row.get("state_ok")),
        "load_ok_count": sum(1 for row in rows if row.get("load_status") == 200),
        "rows": rows,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if summary["load_ok_count"] == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
