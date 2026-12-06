#!/usr/bin/env python3
from __future__ import annotations

import html
import http.server
import importlib.util
import json
import queue
import threading
import time
import urllib.parse
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT_JSON = ROOT / "108_form_action_header_injection_census.json"
OUT_TXT = ROOT / "108_form_action_header_injection_census.out"


def load107():
    spec = importlib.util.spec_from_file_location("c107", ROOT / "107_form_enctype_header_census.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load 107 helper")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


c107 = load107()


def cases() -> list[dict]:
    return [
        {"label": "normal", "action": "/sink/normal"},
        {"label": "pct_crlf_header", "action": "/sink/pct_crlf_header%0d%0aX-Codex-Injected:%20yes"},
        {"label": "pct_lf_header", "action": "/sink/pct_lf_header%0aX-Codex-Injected:%20yes"},
        {"label": "double_pct_crlf", "action": "/sink/double_pct_crlf%250d%250aX-Codex-Injected:%2520yes"},
        {"label": "entity_crlf_header", "action": "/sink/entity_crlf_header&#13;&#10;X-Codex-Injected: yes"},
        {"label": "entity_lf_header", "action": "/sink/entity_lf_header&#10;X-Codex-Injected: yes"},
        {"label": "literal_tab_header", "action": "/sink/literal_tab_header\tX-Codex-Injected: yes"},
        {"label": "space_headerish", "action": "/sink/space_headerish X-Codex-Injected: yes"},
        {"label": "formaction_pct_crlf", "action": "/sink/formaction_base", "button_formaction": "/sink/formaction_pct_crlf%0d%0aX-Codex-Injected:%20yes"},
        {"label": "formaction_entity_crlf", "action": "/sink/formaction_base2", "button_formaction": "/sink/formaction_entity_crlf&#13;&#10;X-Codex-Injected: yes"},
    ]


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "Codex108/1.0"

    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/ping":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"pong")
            return
        if parsed.path.startswith("/case/"):
            label = urllib.parse.unquote(parsed.path.split("/", 2)[2])
            case = self.server.case_by_label.get(label)  # type: ignore[attr-defined]
            if not case:
                self.send_response(404)
                self.end_headers()
                return
            action = case["action"]
            button_formaction = case.get("button_formaction")
            # Do not blanket-escape action; entity cases intentionally rely on
            # HTML attribute decoding to test Firefox's request sanitation.
            button_extra = "" if not button_formaction else f' formaction="{button_formaction}"'
            page = f"""<!doctype html>
<meta charset=utf-8>
<title>{html.escape(label)}</title>
<form id=f method=post enctype="application/x-www-form-urlencoded" action="{action}">
  <input name=field value="{html.escape(label, quote=True)}">
  <button id=b type=submit{button_extra}>go</button>
</form>
<script>setTimeout(() => document.getElementById('b').click(), 120);</script>
"""
            body = page.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or "0")
        body = self.rfile.read(min(length, 200000))
        self.server.events.put(  # type: ignore[attr-defined]
            {
                "requestline": self.requestline,
                "path": self.path,
                "headers": {k.lower(): v for k, v in self.headers.items()},
                "body_len": len(body),
                "body_prefix": body[:300].decode("latin1", "replace"),
            }
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ok")


def start_server(case_list: list[dict]):
    port = c107.free_port()
    events: queue.Queue = queue.Queue()
    server = http.server.ThreadingHTTPServer(("0.0.0.0", port), Handler)
    server.case_by_label = {c["label"]: c for c in case_list}  # type: ignore[attr-defined]
    server.events = events  # type: ignore[attr-defined]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, port, events


def collect_event(events: queue.Queue, label: str) -> dict | None:
    deadline = time.time() + 4
    while time.time() < deadline:
        try:
            ev = events.get(timeout=0.5)
        except queue.Empty:
            continue
        if label in ev.get("path", "") or label in ev.get("body_prefix", "") or label in ev.get("requestline", ""):
            return ev
        return ev
    return None


def main() -> int:
    stack = c107.ensure_stack()
    report: dict = {"approach": "Firefox form action/formaction request splitting census", "stack": stack, "cases": []}
    server = None
    try:
        if not c107.docker_running(c107.CONTAINER):
            raise RuntimeError("container not running")
        case_list = cases()
        server, port, events = start_server(case_list)
        host = c107.choose_host(port)
        report["server_port"] = port
        report["container_host"] = host
        if not host:
            raise RuntimeError("container could not reach host capture server")
        for case in case_list:
            url = f"http://{host}:{port}/case/{urllib.parse.quote(case['label'])}"
            ff = c107.run_firefox(url, "108_" + case["label"])
            ev = collect_event(events, case["label"])
            headers = (ev or {}).get("headers", {})
            row = {
                **case,
                "url": url,
                "firefox": ff,
                "event": ev,
                "injected_header_seen": "x-codex-injected" in headers,
                "requestline_has_raw_control": any(ch in (ev or {}).get("requestline", "") for ch in "\r\n"),
                "path_has_encoded_crlf": "%0d" in (ev or {}).get("path", "").lower() or "%0a" in (ev or {}).get("path", "").lower(),
            }
            report["cases"].append(row)
    except Exception as exc:
        report["exception"] = {"type": type(exc).__name__, "message": str(exc)}
    finally:
        if server is not None:
            server.shutdown()
        c107.cleanup_stack(stack)
    report["summary"] = {
        "submitted_count": sum(1 for c in report.get("cases", []) if c.get("event")),
        "injected_header_labels": [c["label"] for c in report.get("cases", []) if c.get("injected_header_seen")],
        "encoded_crlf_path_labels": [c["label"] for c in report.get("cases", []) if c.get("path_has_encoded_crlf")],
        "exception": report.get("exception"),
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        "# Firefox form action header injection census",
        f"container_host={report.get('container_host')} port={report.get('server_port')}",
        "summary=" + json.dumps(report["summary"], sort_keys=True),
    ]
    for c in report.get("cases", []):
        ev = c.get("event") or {}
        lines.append(f"{c['label']}: injected={c.get('injected_header_seen')} requestline={ev.get('requestline')!r} path={ev.get('path')!r}")
    OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT_TXT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
