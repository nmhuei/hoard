#!/usr/bin/env python3
from __future__ import annotations

import collections
import importlib.util
import json
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
JSON_OUT = ROOT / "99_remote_method_surface_probe.json"
TEXT_OUT = ROOT / "99_remote_method_surface_probe.out"
CTX = ssl.create_default_context()
MARKER = b"NHNC{codex99_remote_method_marker}"
MARKER_TEXT = MARKER.decode()
FLAG_RE = re.compile(rb"NHNC\{[^}\r\n]{1,200}\}")


def load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {file}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


remote17 = load("remote17_for_99", "17_remote_instance_surface_probe.py")
remote85 = load("remote85_for_99", "85_remote_midspan_header_oracle.py")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def web_request(web_url: str, method: str, path: str, body: bytes = b"", headers: dict | None = None) -> dict:
    opener = urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=CTX))
    hdrs = {"User-Agent": "codex99-method-surface", "Connection": "close"}
    if headers:
        hdrs.update(headers)
    if body and "Content-Type" not in hdrs:
        hdrs["Content-Type"] = "application/octet-stream"
    url = urllib.parse.urljoin(web_url.rstrip("/") + "/", path.lstrip("/"))
    req = urllib.request.Request(url, data=body if body else None, headers=hdrs, method=method)
    try:
        with opener.open(req, timeout=15) as res:
            data = res.read(200_000)
            return {
                "method": method,
                "path": path,
                "status": res.status,
                "reason": res.reason,
                "headers": {k.lower(): v for k, v in res.headers.items()},
                "body_len": len(data),
                "body_prefix": data[:700].decode("utf-8", "replace"),
                "flags": [m.group(0).decode("utf-8", "replace") for m in FLAG_RE.finditer(data)],
            }
    except urllib.error.HTTPError as exc:
        data = exc.read(200_000)
        return {
            "method": method,
            "path": path,
            "status": exc.code,
            "reason": exc.reason,
            "headers": {k.lower(): v for k, v in exc.headers.items()},
            "body_len": len(data),
            "body_prefix": data[:700].decode("utf-8", "replace"),
            "flags": [m.group(0).decode("utf-8", "replace") for m in FLAG_RE.finditer(data)],
        }
    except Exception as exc:
        return {"method": method, "path": path, "error": {"type": type(exc).__name__, "message": str(exc)}}


def create_note(web_url: str) -> str | None:
    loc = remote17.create_note(web_url, b"codex99 remote method", b"method probe", "codex99-created")
    if not loc:
        return None
    parsed = urllib.parse.urlparse(loc)
    qs = urllib.parse.parse_qs(parsed.query)
    return qs.get("id", [None])[0]


def slot_text(web_url: str, slot: str) -> str:
    row = web_request(web_url, "GET", f"/drop.php?slot={urllib.parse.quote(slot)}")
    return row.get("body_prefix", "")


def interesting_route(row: dict) -> bool:
    headers = row.get("headers", {})
    csp = headers.get("content-security-policy")
    flags = [f for f in row.get("flags", []) if f != MARKER_TEXT]
    expected_drop_store_ack = (
        row.get("method") == "POST"
        and str(row.get("path", "")).startswith("/drop.php")
        and row.get("body_prefix") == "stored"
    )
    if flags:
        return True
    if row.get("body_len", 0) and not csp and not expected_drop_store_ack and row.get("status") not in {301, 302, 303, 304, 404, 405}:
        return True
    return False


def main() -> int:
    report: dict = {"routes": [], "store_results": []}
    rc = 0
    start_report: dict = {}
    try:
        start_report, web_url = remote85.start_remote_instance()
        report["start"] = start_report
        report["web_url"] = web_url
        if not web_url:
            rc = 1
            return rc

        health = web_request(web_url, "GET", "/")
        note_id = create_note(web_url)
        report["health"] = health
        report["note_id"] = note_id

        methods = ["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
        routes = [
            "/",
            "/draft.php",
            f"/view.php?id={note_id or '0' * 32}",
            "/drop.php?slot=codex99-read",
            "/archive/receipt",
        ]
        for route in routes:
            for method in methods:
                body = MARKER + b":" + method.encode() + b":" + route.encode()
                report["routes"].append(web_request(web_url, method, route, body=body))
                time.sleep(0.03)

        for method in methods:
            slot = f"codex99-store-{method.lower()}"
            before = slot_text(web_url, slot)
            res = web_request(web_url, method, f"/drop.php?slot={slot}", body=MARKER + b":" + method.encode())
            after = slot_text(web_url, slot)
            report["store_results"].append(
                {
                    "method": method,
                    "status": res.get("status"),
                    "stored_marker": "codex99_remote_method_marker" in after,
                    "before_len": len(before),
                    "after_len": len(after),
                    "response_flags": [f for f in res.get("flags", []) if f != MARKER_TEXT],
                }
            )
    except Exception as exc:
        report["exception"] = {"type": type(exc).__name__, "message": str(exc)}
        rc = 1
    finally:
        try:
            if start_report:
                remote85.delete_remote_instance(start_report)
        except Exception as exc:
            report["delete_exception"] = {"type": type(exc).__name__, "message": str(exc)}
        report["delete"] = start_report.get("delete_response") if start_report else None
        counts = collections.Counter(str(r.get("status", r.get("error", {}).get("type", "unknown"))) for r in report.get("routes", []))
        unexpected_store = [r for r in report.get("store_results", []) if r["method"] != "POST" and r["stored_marker"]]
        interesting = [r for r in report.get("routes", []) if interesting_route(r)] + [{"unexpected_store": r} for r in unexpected_store]
        report["status_counts"] = dict(counts)
        report["interesting_count"] = len(interesting)
        report["interesting"] = interesting[:80]
        JSON_OUT.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
        lines = [
            "# remote method surface probe",
            f"web_url={report.get('web_url')}",
            f"pow_status={report.get('start', {}).get('pow_response', {}).get('status')}",
            f"start_status={report.get('start', {}).get('start_response', {}).get('status')}",
            f"health_status={report.get('health', {}).get('status')}",
            f"note_id={report.get('note_id')}",
            f"route_count={len(report.get('routes', []))} status_counts={dict(counts)}",
            f"interesting_count={len(interesting)} exception={report.get('exception')}",
            "store_results=" + json.dumps(report.get("store_results", []), sort_keys=True),
            f"delete={report.get('delete')}",
        ]
        TEXT_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(TEXT_OUT.read_text())
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
