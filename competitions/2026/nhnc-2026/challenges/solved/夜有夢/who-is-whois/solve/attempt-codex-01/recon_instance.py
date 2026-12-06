#!/usr/bin/env python3
import html.parser
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "http://13e9b7b5e25940d4984da5247fa09d900.chal2.teagod.tech:8003"
OUT = Path(__file__).resolve().parent / "instance_recon"
OUT.mkdir(exist_ok=True)

class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.forms = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in {"a", "link", "script", "img"}:
            for k in ("href", "src"):
                if k in d:
                    self.links.append((tag, k, d[k]))
        if tag == "form":
            self.forms.append(d)

def fetch(path, method="GET", data=None):
    url = urllib.parse.urljoin(BASE + "/", path)
    body = None
    headers = {"User-Agent": "codex-ctf-recon"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            content = r.read()
            return r.status, dict(r.headers), content
    except Exception as e:
        return None, {"error": repr(e)}, b""

paths = [
    "/",
    "/robots.txt",
    "/sitemap.xml",
    "/whois",
    "/api/whois",
    "/lookup",
    "/query",
    "/flag",
    "/health",
]

summary = []
for path in paths:
    status, headers, content = fetch(path)
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", path.strip("/") or "root")
    (OUT / f"{safe}.headers").write_text(f"{status}\n{headers}\n", errors="replace")
    (OUT / f"{safe}.body").write_bytes(content)
    summary.append(f"{path} -> {status} {headers.get('content-type','')}, {len(content)} bytes")

root = (OUT / "root.body").read_text(errors="replace")
p = Links()
p.feed(root)
summary.append("links:")
for item in p.links:
    summary.append(f"  {item}")
summary.append("forms:")
for item in p.forms:
    summary.append(f"  {item}")
for m in re.finditer(r"NHNC\{[^}\s]{0,200}\}", root):
    summary.append(f"FLAG_IN_ROOT {m.group(0)}")

(OUT / "summary.txt").write_text("\n".join(summary) + "\n")
print((OUT / "summary.txt").read_text())
print("--- root preview ---")
print(root[:4000])
