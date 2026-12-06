#!/usr/bin/env python3
import http.client
import json
import re
import time
import urllib.parse
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parent
OUT_JSON = ROOT / "98_local_method_surface_probe.json"
OUT_TEXT = ROOT / "98_local_method_surface_probe.out"
HOST = "127.0.0.1"
PORT = 18080
BASE = f"http://{HOST}:{PORT}"
MARKER = b"NHNC{codex98_method_probe_marker}"
MARKER_TEXT = MARKER.decode()
FLAG_RE = re.compile(rb"NHNC\{[^}\r\n]{1,200}\}")


def request(method: str, path: str, body: bytes = b"", headers: Optional[dict] = None) -> dict:
    conn = http.client.HTTPConnection(HOST, PORT, timeout=8)
    hdrs = {"Connection": "close"}
    if headers:
        hdrs.update(headers)
    if body and "Content-Type" not in hdrs:
        hdrs["Content-Type"] = "application/octet-stream"
    try:
        conn.request(method, path, body=body, headers=hdrs)
        resp = conn.getresponse()
        data = resp.read(8192)
        return {
            "method": method,
            "path": path,
            "status": resp.status,
            "reason": resp.reason,
            "headers": {k.lower(): v for k, v in resp.getheaders()},
            "body_len": len(data),
            "body_prefix": data[:600].decode("utf-8", "replace"),
            "flags": [m.group(0).decode("utf-8", "replace") for m in FLAG_RE.finditer(data)],
        }
    except Exception as exc:
        return {"method": method, "path": path, "error": repr(exc)}
    finally:
        conn.close()


def create_note() -> Optional[str]:
    params = urllib.parse.urlencode(
        {
            "slot": "codex98-created",
            "name": "method surface",
            "memo": "method probe",
        }
    )
    res = request(
        "POST",
        "/draft.php",
        params.encode(),
        {"Content-Type": "application/x-www-form-urlencoded"},
    )
    loc = res.get("headers", {}).get("location", "")
    parsed = urllib.parse.urlparse(loc)
    qs = urllib.parse.parse_qs(parsed.query)
    return qs.get("id", [None])[0]


def slot_text(slot: str) -> str:
    res = request("GET", f"/drop.php?slot={urllib.parse.quote(slot)}")
    return res.get("body_prefix", "")


def main() -> int:
    health = request("GET", "/")
    note_id = create_note()
    routes = [
        "/",
        "/draft.php",
        f"/view.php?id={note_id or '0' * 32}",
        "/drop.php?slot=codex98-read",
        "/archive/receipt",
    ]
    methods = ["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "TRACE"]

    route_results = []
    for route in routes:
        for method in methods:
            body = MARKER + b":" + method.encode() + b":" + route.encode()
            route_results.append(request(method, route, body=body))
            time.sleep(0.02)

    store_results = []
    for method in methods:
        slot = f"codex98-store-{method.lower()}"
        before = slot_text(slot)
        res = request(method, f"/drop.php?slot={slot}", body=MARKER + b":" + method.encode())
        after = slot_text(slot)
        store_results.append(
            {
                "method": method,
                "status": res.get("status"),
                "stored_marker": "codex98_method_probe_marker" in after,
                "before_len": len(before),
                "after_len": len(after),
                "response_flags": res.get("flags", []),
            }
        )

    interesting = []
    for row in route_results:
        headers = row.get("headers", {})
        csp = headers.get("content-security-policy")
        flags = [f for f in row.get("flags", []) if f != MARKER_TEXT]
        expected_drop_store_ack = (
            row.get("method") == "POST"
            and str(row.get("path", "")).startswith("/drop.php")
            and row.get("body_prefix") == "stored"
        )
        if flags or (
            row.get("body_len", 0)
            and not csp
            and not expected_drop_store_ack
            and row.get("status") not in {301, 302, 303, 304, 404, 405}
        ):
            interesting.append(row)
    for row in store_results:
        if row["method"] != "POST" and row["stored_marker"]:
            interesting.append({"unexpected_store": row})

    result = {
        "approach": "local HTTP method semantic surface probe",
        "base": BASE,
        "health_status": health.get("status"),
        "note_id": note_id,
        "route_result_count": len(route_results),
        "store_results": store_results,
        "interesting_count": len(interesting),
        "interesting": interesting,
        "status_counts": {},
    }
    for row in route_results:
        key = str(row.get("status", row.get("error", "unknown")))
        result["status_counts"][key] = result["status_counts"].get(key, 0) + 1

    OUT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        f"base={BASE}",
        f"health_status={result['health_status']}",
        f"note_id={note_id}",
        f"status_counts={result['status_counts']}",
        f"interesting_count={len(interesting)}",
        "store_results=" + json.dumps(store_results, sort_keys=True),
    ]
    OUT_TEXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
