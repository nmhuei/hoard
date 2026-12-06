#!/usr/bin/env python3
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse


ROOT = Path(__file__).resolve().parent
HTML = ROOT / "pairwise_attack.html"
EVENTS = ROOT / "gpt_bot_events.jsonl"
PORT = 8765


def payload_html():
    return HTML.read_text()


class Handler(BaseHTTPRequestHandler):
    def send_body(self, status, body, ctype="text/plain; charset=utf-8"):
        if isinstance(body, str):
            body = body.encode()
        self.send_response(status)
        self.send_header("content-type", ctype)
        self.send_header("content-length", str(len(body)))
        self.send_header("access-control-allow-origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def record(self, event):
        event["_server_time"] = time.time()
        with EVENTS.open("a") as f:
            f.write(json.dumps(event, sort_keys=True) + "\n")
        print(json.dumps(event, sort_keys=True), flush=True)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            return self.send_body(200, payload_html(), "text/html; charset=utf-8")
        if parsed.path == "/log":
            qs = parse_qs(parsed.query)
            msg = qs.get("m", [""])[0]
            self.record({"event": "log", "message": msg})
            return self.send_body(204, b"")
        if parsed.path == "/events":
            return self.send_body(200, EVENTS.read_text() if EVENTS.exists() else "")
        return self.send_body(404, "not found")

    def do_POST(self):
        parsed = urlparse(self.path)
        length = int(self.headers.get("content-length", "0"))
        raw = self.rfile.read(length)
        if parsed.path == "/log":
            self.record({"event": "post-log", "raw": raw.decode(errors="replace")})
            return self.send_body(204, b"")
        return self.send_body(404, "not found")

    def log_message(self, fmt, *args):
        return


def main():
    EVENTS.write_text("")
    print(f"serving {HTML} on http://127.0.0.1:{PORT}/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
