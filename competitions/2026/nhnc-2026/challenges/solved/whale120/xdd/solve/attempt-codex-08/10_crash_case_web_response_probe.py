#!/usr/bin/env python3
from __future__ import annotations

import base64
import json
import os
import re
import socket
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = int(os.environ.get("APP_PORT", "18080"))
BASE = f"http://{HOST}:{PORT}"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def req(path: str, data: bytes | None = None, headers: dict[str, str] | None = None):
    r = urllib.request.Request(BASE + path, data=data, headers=headers or {})
    try:
        with OPENER.open(r, timeout=10) as res:
            return res.status, dict(res.headers), res.read(1_000_000)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read(1_000_000)


def raw_get(path: str, timeout: float = 5.0) -> bytes:
    request = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {HOST}:8080\r\n"
        "User-Agent: codex08-crash-response-probe\r\n"
        "Connection: close\r\n\r\n"
    ).encode()
    with socket.create_connection((HOST, PORT), timeout=timeout) as s:
        s.settimeout(timeout)
        s.sendall(request)
        chunks = []
        while True:
            try:
                data = s.recv(65536)
            except socket.timeout:
                break
            if not data:
                break
            chunks.append(data)
            if sum(len(c) for c in chunks) > 1_000_000:
                break
        return b"".join(chunks)


def create_note(case: dict) -> str | None:
    name = base64.b64decode(case["name_b64"])
    memo = base64.b64decode(case["memo_b64"])
    body = b"&".join(
        [
            b"name=" + urllib.parse.quote_from_bytes(name).encode(),
            b"memo=" + urllib.parse.quote_from_bytes(memo).encode(),
            b"slot=codex08-crash-" + case["id"].encode(),
        ]
    )
    status, headers, _body = req("/draft.php", body, {"Content-Type": "application/x-www-form-urlencoded"})
    loc = headers.get("Location", "")
    return loc if status == 303 and "id=" in loc else None


def main() -> int:
    cases = {case["id"]: case for case in json.loads((ROOT / "06_cases.json").read_text())}
    fuzz = json.loads((ROOT / "06_folio_escaper_property_fuzz.json").read_text())
    crash_ids = [c["id"] for c in fuzz.get("crashes", [])]
    selected_ids = crash_ids[:24]
    results = []
    for cid in selected_ids:
        case = cases[cid]
        loc = create_note(case)
        if not loc:
            results.append({"id": cid, "label": case["label"], "create_failed": True})
            continue
        raw = raw_get(loc)
        head, _, body = raw.partition(b"\r\n\r\n")
        status_line = head.splitlines()[0].decode("latin1", "replace") if head else ""
        csp_present = b"Content-Security-Policy:" in head
        attacker_markers = [
            marker.decode()
            for marker in [b"<script", b"<img", b"<meta", b"onerror", b"alert(1)", b"NHNC{", b"PRIVATE"]
            if marker.lower() in body.lower()
        ]
        results.append(
            {
                "id": cid,
                "label": case["label"],
                "location": loc,
                "raw_len": len(raw),
                "status_line": status_line,
                "csp_present": csp_present,
                "body_len": len(body),
                "attacker_markers": attacker_markers,
                "head_prefix": head.decode("latin1", "replace")[:800],
                "body_prefix_repr": repr(body[:500]),
            }
        )
    report = {
        "base": BASE,
        "selected_count": len(selected_ids),
        "results": results,
        "no_csp_with_body": [r["id"] for r in results if not r.get("csp_present") and r.get("body_len", 0) > 0],
        "marker_cases": [r["id"] for r in results if r.get("attacker_markers")],
        "status_counts": {},
    }
    for r in results:
        key = r.get("status_line", "create_failed")
        report["status_counts"][key] = report["status_counts"].get(key, 0) + 1
    (ROOT / "10_crash_case_web_response_probe.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    lines = ["# crash-case web response probe", f"base={BASE}", f"selected={len(selected_ids)}"]
    for r in results:
        lines.append(
            f"{r.get('id')} {r.get('label')}: status={r.get('status_line')} raw_len={r.get('raw_len')} "
            f"body_len={r.get('body_len')} csp={r.get('csp_present')} markers={r.get('attacker_markers')}"
        )
    lines.append("no_csp_with_body=" + json.dumps(report["no_csp_with_body"]))
    lines.append("marker_cases=" + json.dumps(report["marker_cases"]))
    (ROOT / "10_crash_case_web_response_probe.out").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
