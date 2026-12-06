#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ATTEMPT = Path(__file__).resolve().parent
CHAL = ATTEMPT.parents[1]
OUT = ATTEMPT / "cached_route_sink_audit"

SUSPICIOUS = [
    "readflag",
    "/flag",
    "flag.txt",
    "child_process",
    "exec",
    "execFile",
    "spawn",
    "sendFile",
    "createReadStream",
    "readFile",
    "writeFile",
    "unlink",
    "rename",
    "fetch",
    "request",
    "http://",
    "https://",
    "SIGNER_SECRET",
    "PRIVATE_KEY",
    "PUBLIC_KEY",
    "sign-token",
    "upload",
    "dashboard",
    "public-key",
    "process",
    "debug",
    "health",
    "preview",
    "render",
    "template",
    "eval",
    "Function",
    "vm.",
]


def ascii_strings(data: bytes, min_len: int = 4) -> list[str]:
    out = []
    cur = bytearray()
    for b in data:
        if b in (9, 10, 13) or 32 <= b < 127:
            cur.append(b)
        else:
            if len(cur) >= min_len:
                out.append(cur.decode("utf-8", "replace"))
            cur.clear()
    if len(cur) >= min_len:
        out.append(cur.decode("utf-8", "replace"))
    return out


def routeish(s: str) -> bool:
    if s.startswith("/") and len(s) <= 120:
        return True
    if re.fullmatch(r"[A-Za-z0-9_.:/?&=%-]{1,120}", s) and "/" in s:
        return True
    return False


def load_json(path: Path):
    if not path.exists():
        return None
    return json.loads(path.read_text(errors="replace"))


def collect_registered() -> dict:
    web_report = load_json(CHAL / "solve" / "attempt-codex-04" / "v8_server_real_deps_harness" / "report.json") or {}
    signer_web = load_json(CHAL / "solve" / "attempt-codex-04" / "v8_token_signer_introspect" / "whcms-web" / "report.json") or {}
    signer_report = load_json(CHAL / "solve" / "attempt-codex-04" / "v8_token_signer_introspect" / "whcms-signer" / "report.json") or {}
    return {
        "web_routes": web_report.get("routeSummary", []),
        "web_route_log": web_report.get("routeLog", []),
        "signer_registered_from_web_blobset": signer_web.get("registered", []),
        "signer_registered_from_signer_blobset": signer_report.get("registered", []),
    }


def scan_files() -> list[dict]:
    targets = []
    for base in [
        CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract" / "whcms-web",
        CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract" / "whcms-signer",
        CHAL / "solve" / "attempt-codex-04" / "pkg_vfs_extract_all" / "whcms-web",
    ]:
        targets.extend(sorted(base.glob("snapshot__chal__src__*.type0.brdec")))
    for base in [
        CHAL / "solve" / "attempt-codex-04" / "bytecode_inputs_complete" / "whcms-web",
        CHAL / "solve" / "attempt-codex-04" / "bytecode_inputs_complete" / "whcms-signer",
    ]:
        targets.extend(sorted(base.glob("*.jsc")))
    seen = set()
    rows = []
    for path in targets:
        if path in seen or not path.exists():
            continue
        seen.add(path)
        strings = ascii_strings(path.read_bytes())
        suspicious = []
        route_strings = []
        for s in strings:
            if routeish(s):
                route_strings.append(s)
            low = s.lower()
            matched = [k for k in SUSPICIOUS if k.lower() in low]
            if matched:
                suspicious.append({"string": s[:500], "matched": matched})
        rows.append(
            {
                "path": str(path.relative_to(CHAL)),
                "size": path.stat().st_size,
                "string_count": len(strings),
                "routeish": sorted(set(route_strings))[:300],
                "suspicious": suspicious[:500],
            }
        )
    return rows


def scan_bytecode_stdout() -> list[dict]:
    rows = []
    for path in [
        CHAL / "solve" / "attempt-codex-04" / "embedded_print_bytecode_exec" / "server.js.stdout",
        CHAL / "solve" / "attempt-codex-04" / "embedded_print_bytecode_exec" / "signer.js.stdout",
    ]:
        if not path.exists():
            continue
        text = path.read_text(errors="replace")
        hits = []
        for line in text.splitlines():
            low = line.lower()
            matched = [k for k in SUSPICIOUS if k.lower() in low]
            if matched or "<String[" in line and any(x in low for x in ["/", "flag", "sign", "upload", "debug", "health", "process"]):
                hits.append({"line": line[:600], "matched": matched})
        rows.append({"path": str(path.relative_to(CHAL)), "hits": hits[:1000], "hit_count": len(hits)})
    return rows


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    registered = collect_registered()
    file_scans = scan_files()
    bytecode_hits = scan_bytecode_stdout()

    all_route_strings = sorted({s for row in file_scans for s in row["routeish"]})
    all_suspicious = []
    for row in file_scans:
        for hit in row["suspicious"]:
            all_suspicious.append({"path": row["path"], **hit})
    registered_route_strings = sorted(
        {
            route.get("path")
            for route in registered.get("web_routes", [])
            if isinstance(route, dict) and route.get("path")
        }
        | {
            args[0].strip('"')
            for row in registered.get("signer_registered_from_signer_blobset", [])
            for args in [row.get("args", [])]
            if row.get("method") == "post" and args
        }
    )
    routeish_unregistered = [s for s in all_route_strings if s not in registered_route_strings]
    report = {
        "registered": registered,
        "registered_route_strings": registered_route_strings,
        "routeish_strings": all_route_strings,
        "routeish_unregistered": routeish_unregistered,
        "suspicious_strings": all_suspicious,
        "file_scans": file_scans,
        "bytecode_stdout_hits": bytecode_hits,
    }
    summary = {
        "registered_route_strings": registered_route_strings,
        "routeish_unregistered_count": len(routeish_unregistered),
        "routeish_unregistered_sample": routeish_unregistered[:80],
        "suspicious_count": len(all_suspicious),
        "high_value_suspicious": [
            h
            for h in all_suspicious
            if any(k in {m.lower() for m in h["matched"]} for k in ["readflag", "/flag", "flag.txt", "child_process", "exec", "sendfile"])
        ][:120],
        "bytecode_stdout_hit_counts": {row["path"]: row["hit_count"] for row in bytecode_hits},
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
