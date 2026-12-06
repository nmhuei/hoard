#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DIST = ROOT / "work" / "handout_copy" / "dist"
OUT_JSON = ROOT / "101_service_config_graph_audit.json"
OUT_TEXT = ROOT / "101_service_config_graph_audit.out"

FILES = [
    "Dockerfile",
    "supervisord.conf",
    "apache/000-default.conf",
    "php.ini",
    "app/public/index.php",
    "app/public/draft.php",
    "app/public/view.php",
    "app/public/drop.php",
    "app/src/common.php",
    "reviewer/server.py",
    "private_service/service.py",
]


PATTERNS = {
    "listen_or_port": re.compile(r"\b(?:Listen|ports?|target|PORT|serve_forever|ThreadingHTTPServer|bind|:)(?:\s*[=:])?\s*['\"]?([0-9]{2,5})", re.I),
    "proxy_or_alias": re.compile(r"\b(ProxyPass|ProxyPassReverse|Alias|ScriptAlias|RewriteRule|RewriteMap|SetHandler|AddHandler)\b", re.I),
    "network_literal": re.compile(r"(127\.0\.0\.1|localhost|0\.0\.0\.0|8080|8081|9100|archive/receipt|drop\.php|view\.php|draft\.php)", re.I),
    "server_fetch": re.compile(r"\b(curl|requests\.|urllib\.request|file_get_contents\s*\(\s*['\"]https?://|fsockopen|socket_create|stream_socket_client)\b", re.I),
    "process_exec": re.compile(r"\b(subprocess\.run|shell_exec|system\s*\(|passthru|proc_open|popen)\b", re.I),
}


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def scan_file(path: Path) -> dict:
    text = path.read_text("utf-8", "replace")
    rows = []
    hits = {key: [] for key in PATTERNS}
    for idx, line in enumerate(text.splitlines(), 1):
        for key, rx in PATTERNS.items():
            if rx.search(line):
                hits[key].append({"line": idx, "text": line.strip()[:260]})
                rows.append({"line": idx, "kind": key, "text": line.strip()[:260]})
    return {"path": rel(path), "line_count": len(text.splitlines()), "hits": hits, "rows": rows}


def derive_edges(scans: list[dict]) -> list[dict]:
    edges = []
    text_by_path = {s["path"]: "\n".join(r["text"] for r in s["rows"]) for s in scans}
    apache = text_by_path.get("work/handout_copy/dist/apache/000-default.conf", "")
    supervisor = text_by_path.get("work/handout_copy/dist/supervisord.conf", "")
    reviewer = text_by_path.get("work/handout_copy/dist/reviewer/server.py", "")
    private = text_by_path.get("work/handout_copy/dist/private_service/service.py", "")

    if "8080" in apache:
        edges.append({"from": "external Web port", "to": "Apache public PHP app", "evidence": "apache vhost/port 8080"})
    if "8081" in supervisor or "reviewer" in supervisor:
        edges.append({"from": "external Review port", "to": "reviewer/server.py", "evidence": "supervisor reviewer command"})
    if "9100" in private:
        edges.append({"from": "loopback 127.0.0.1:9100", "to": "private_service/service.py", "evidence": "private ThreadingHTTPServer bind"})
    if "firefox-esr" in reviewer and "allowed_url" in reviewer:
        edges.append({"from": "reviewer/server.py", "to": "Firefox visit to allowed public URL", "evidence": "allowed_url + firefox-esr"})
    if "/archive/receipt" in private:
        edges.append({"from": "private_service/service.py", "to": "PRIVATE_RECEIPT response", "evidence": "exact /archive/receipt path"})
    return edges


def main() -> int:
    scans = []
    missing = []
    for name in FILES:
        path = DIST / name
        if path.exists():
            scans.append(scan_file(path))
        else:
            missing.append(name)

    proxy_hits = []
    server_fetch_hits = []
    process_exec_hits = []
    network_hits = []
    for scan in scans:
        for row in scan["hits"]["proxy_or_alias"]:
            proxy_hits.append({"path": scan["path"], **row})
        for row in scan["hits"]["server_fetch"]:
            server_fetch_hits.append({"path": scan["path"], **row})
        for row in scan["hits"]["process_exec"]:
            process_exec_hits.append({"path": scan["path"], **row})
        for row in scan["hits"]["network_literal"]:
            network_hits.append({"path": scan["path"], **row})

    full_text = {s["path"]: (DIST / Path(s["path"]).relative_to("work/handout_copy/dist")).read_text("utf-8", "replace") for s in scans}
    apache_proxy_hits = [h for h in proxy_hits if "/apache/" in h["path"]]
    reviewer_text = next((txt for path, txt in full_text.items() if path.endswith("/reviewer/server.py")), "")
    derived = {
        "approach": "service/config exposure graph audit",
        "file_count": len(scans),
        "missing": missing,
        "edges": derive_edges(scans),
        "proxy_or_alias_hit_count": len(proxy_hits),
        "proxy_or_alias_hits": proxy_hits,
        "server_fetch_hit_count": len(server_fetch_hits),
        "server_fetch_hits": server_fetch_hits,
        "process_exec_hit_count": len(process_exec_hits),
        "process_exec_hits": process_exec_hits,
        "network_literal_hit_count": len(network_hits),
        "network_literal_hits": network_hits,
        "conclusion": {
            "public_apache_proxy_to_private": bool(apache_proxy_hits),
            "php_server_side_receipt_fetch": any("app/" in h["path"] for h in server_fetch_hits),
            "reviewer_launches_firefox_only": "subprocess.run" in reviewer_text and "firefox-esr" in reviewer_text,
            "private_receipt_loopback_only": any("127.0.0.1" in h["text"] and "9100" in h["text"] for h in network_hits),
        },
        "scans": scans,
    }
    OUT_JSON.write_text(json.dumps(derived, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        "# service/config graph audit",
        f"file_count={len(scans)} missing={missing}",
        f"proxy_or_alias_hit_count={len(proxy_hits)}",
        f"server_fetch_hit_count={len(server_fetch_hits)}",
        f"process_exec_hit_count={len(process_exec_hits)}",
        f"network_literal_hit_count={len(network_hits)}",
        "conclusion=" + json.dumps(derived["conclusion"], sort_keys=True),
    ]
    for edge in derived["edges"]:
        lines.append(f"edge {edge['from']} -> {edge['to']} ({edge['evidence']})")
    OUT_TEXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT_TEXT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
