#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import socket
import subprocess
import time
import zipfile
from pathlib import Path


ROOT = Path("/work/solve/attempt-codex-08") if Path("/work").exists() else Path(__file__).resolve().parent
CHAL_ROOT = Path("/work") if Path("/work").exists() else ROOT.parents[2]
DIST = CHAL_ROOT / "handout" / "dist.zip"
WORK = ROOT / "work"
SERVICE = WORK / "63_private_service.py"
JSON_OUT = ROOT / "63_private_service_contract_probe.json"
TEXT_OUT = ROOT / "63_private_service_contract_probe.out"
RECEIPT = "NHNC{codex63_local_private_receipt}"


def extract_service() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DIST) as zf:
        SERVICE.write_bytes(zf.read("dist/private_service/service.py"))


def wait_port(port: int, deadline: float) -> bool:
    while time.time() < deadline:
        with socket.socket() as s:
            s.settimeout(0.1)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
        time.sleep(0.05)
    return False


def raw_http(label: str, request: bytes) -> dict:
    rec = {"label": label, "request": request.decode("latin1", "replace")}
    data = b""
    try:
        with socket.create_connection(("127.0.0.1", 9100), timeout=2) as s:
            s.settimeout(2)
            s.sendall(request)
            while True:
                try:
                    chunk = s.recv(4096)
                except socket.timeout:
                    break
                if not chunk:
                    break
                data += chunk
                if len(data) > 20000:
                    break
    except Exception as exc:
        rec["error"] = type(exc).__name__ + ":" + str(exc)
    text = data.decode("latin1", "replace")
    head, _, body = text.partition("\r\n\r\n")
    status = None
    if head.startswith("HTTP/"):
        parts = head.split(" ", 2)
        if len(parts) >= 2 and parts[1].isdigit():
            status = int(parts[1])
    headers = {}
    for line in head.split("\r\n")[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip().lower()] = v.strip()
    rec.update(
        {
            "status": status,
            "headers": headers,
            "body_len": len(body.encode("latin1", "replace")),
            "body_head": body[:200],
            "receipt_in_body": RECEIPT in body,
            "raw_head": head[:800],
        }
    )
    return rec


def request(method: str, target: str, origin: str | None = None, extra: list[tuple[str, str]] | None = None) -> bytes:
    lines = [
        f"{method} {target} HTTP/1.1",
        "Host: 127.0.0.1:9100",
        "Connection: close",
    ]
    if origin is not None:
        lines.append(f"Origin: {origin}")
    for k, v in extra or []:
        lines.append(f"{k}: {v}")
    return ("\r\n".join(lines) + "\r\n\r\n").encode("latin1")


def main() -> int:
    extract_service()
    env = os.environ.copy()
    env["PRIVATE_RECEIPT"] = RECEIPT
    proc = subprocess.Popen(
        ["python3", str(SERVICE)],
        cwd=str(CHAL_ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        if not wait_port(9100, time.time() + 3):
            raise RuntimeError("private service did not listen on 9100")
        cases = [
            ("get-no-origin", request("GET", "/archive/receipt")),
            ("get-allowed-origin-127", request("GET", "/archive/receipt", "http://127.0.0.1:8080")),
            ("get-allowed-origin-localhost", request("GET", "/archive/receipt", "http://localhost:8080")),
            ("get-null-origin", request("GET", "/archive/receipt", "null")),
            ("get-evil-origin", request("GET", "/archive/receipt", "http://attacker.invalid")),
            ("options-allowed", request("OPTIONS", "/archive/receipt", "http://127.0.0.1:8080")),
            ("options-other-path", request("OPTIONS", "/anything", "http://127.0.0.1:8080")),
            ("head-receipt", request("HEAD", "/archive/receipt", "http://127.0.0.1:8080")),
            ("post-receipt", request("POST", "/archive/receipt", "http://127.0.0.1:8080", [("Content-Length", "0")])),
            ("get-query", request("GET", "/archive/receipt?x=1", "http://127.0.0.1:8080")),
            ("get-trailing-slash", request("GET", "/archive/receipt/", "http://127.0.0.1:8080")),
            ("get-encoded-slash", request("GET", "/archive%2freceipt", "http://127.0.0.1:8080")),
            ("get-dot-segment", request("GET", "/archive/../archive/receipt", "http://127.0.0.1:8080")),
            (
                "get-absolute-form",
                request("GET", "http://127.0.0.1:9100/archive/receipt", "http://127.0.0.1:8080"),
            ),
        ]
        results = [raw_http(label, req) for label, req in cases]
    finally:
        proc.terminate()
        try:
            out, err = proc.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = proc.communicate(timeout=2)

    interesting = [
        r
        for r in results
        if r.get("receipt_in_body")
        or r.get("headers", {}).get("access-control-allow-origin")
        or r.get("status") not in {200, 204, 404, 501}
    ]
    summary = {
        "service_path": str(SERVICE),
        "receipt": RECEIPT,
        "results": results,
        "interesting": interesting,
        "service_stdout": out[:1000],
        "service_stderr": err[:1000],
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = [
        "# private service contract probe",
        f"case_count={len(results)} interesting_count={len(interesting)}",
    ]
    for r in results:
        lines.append(
            f"{r['label']}: status={r.get('status')} body_len={r.get('body_len')} "
            f"receipt={r.get('receipt_in_body')} acao={r.get('headers', {}).get('access-control-allow-origin')!r} "
            f"allow_methods={r.get('headers', {}).get('access-control-allow-methods')!r}"
        )
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
