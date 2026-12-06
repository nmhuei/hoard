import http.server
import os
import json

FLAG = os.environ.get("FLAG", "NHNC{test_flag_change_me}")
HIT_FILE = "/tmp/chal_hit"
HIT_INFO_FILE = "/tmp/chal_hit_info"

INTERNAL_HOSTS = {"chal", "chal-panel", "localhost", "127.0.0.1"}


class ChalHandler(http.server.BaseHTTPRequestHandler):
    def _is_internal_request(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        return host in INTERNAL_HOSTS

    def _render_page(self, hit, hit_info=None):
        if hit:
            return ("<!DOCTYPE html><html><head><meta charset=\"utf-8\"><title>chal-panel</title>"
                    "<style>body{background:#0a0a0a;color:#fff;font-family:monospace;display:flex;"
                    "justify-content:center;align-items:center;height:100vh;margin:0}"
                    ".box{text-align:center;padding:3em;border:2px solid #0f0;border-radius:12px}"
                    "h1{color:#0f0}.flag{font-size:2em;letter-spacing:2px;margin:1em 0;"
                    "background:#1a1a1a;padding:0.5em 1em;border-radius:8px}</style></head><body>"
                    "<div class=\"box\"><h1>SSRF DETECTED</h1>"
                    "<div class=\"flag\">" + FLAG + "</div>"
                    "</div></body></html>").encode()
        return ("<!DOCTYPE html><html><head><meta charset=\"utf-8\"><title>chal-panel</title>"
                "<style>body{background:#0a0a0a;color:#fff;font-family:monospace;display:flex;"
                "justify-content:center;align-items:center;height:100vh;margin:0}"
                ".box{text-align:center;padding:3em;border:2px solid #555;border-radius:12px}"
                "h1{color:#888}.waiting{font-size:1.2em;color:#555}</style></head><body>"
                "<div class=\"box\"><h1>WAITING</h1>"
                "<p class=\"waiting\"><code>http://chal:8080/hitme</code></p>"
                "</div></body></html>").encode()

    def _check_hit(self):
        return os.path.exists(HIT_FILE)

    def do_GET(self):
        if self.path == "/hitme":
            hit_info = {
                "path": self.path,
                "headers": dict(self.headers),
                "client_address": self.client_address[0],
            }
            if self._is_internal_request():
                with open(HIT_FILE, "w") as f:
                    f.write("1")
                with open(HIT_INFO_FILE, "w") as f:
                    json.dump(hit_info, f)
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"hit logged")
            return

        hit_info = None
        hit = self._check_hit()
        if hit and os.path.exists(HIT_INFO_FILE):
            with open(HIT_INFO_FILE) as f:
                hit_info = json.load(f)
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(self._render_page(hit, hit_info))

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()


def main():
    port = int(os.environ.get("PORT", 8080))
    server = http.server.HTTPServer(("0.0.0.0", port), ChalHandler)
    print(f"chal-panel listening on 0.0.0.0:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
